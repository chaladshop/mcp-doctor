#!/usr/bin/env python3
"""mcp-doctor — Zero-dependency MCP Server & Agent Skill Health Auditor, Latency Benchmarker & stdio MCP Server."""
from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

VERSION = "0.1.0"

SECRET_PATTERNS = [
    ("openai_key", re.compile(r"sk-[A-Za-z0-9]{20,}")),
    ("stripe_live", re.compile(r"sk_live_[A-Za-z0-9]{16,}")),
    ("resend_key", re.compile(r"re_[A-Za-z0-9_]{20,}")),
    ("github_pat", re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}")),
    ("aws_key", re.compile(r"AKIA[0-9A-Z]{16}")),
]


def probe_stdio(command: str, timeout_s: float = 10.0) -> dict[str, Any]:
    argv = shlex.split(command)
    t0 = time.perf_counter()
    proc = subprocess.Popen(
        argv,
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    init_req = {
        "jsonrpc": "2.0",
        "id": 1,
        "method": "initialize",
        "params": {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "mcp-doctor", "version": VERSION},
        },
    }
    list_req = {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}}
    payload = json.dumps(init_req) + "\n" + json.dumps(list_req) + "\n"
    try:
        out, err = proc.communicate(payload, timeout=timeout_s)
    except subprocess.TimeoutExpired:
        proc.kill()
        out, err = proc.communicate()
        return {"ok": False, "error": f"timeout after {timeout_s}s", "stderr": err[:400]}
    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)

    responses: dict[int, dict[str, Any]] = {}
    parse_errors = []
    for line in out.splitlines():
        line = line.strip()
        if not line:
            continue
        try:
            obj = json.loads(line)
            if isinstance(obj, dict) and isinstance(obj.get("id"), int):
                responses[obj["id"]] = obj
        except Exception as e:
            parse_errors.append(f"non-json stdout line: {line[:80]} ({e})")

    init_res = (responses.get(1) or {}).get("result") or {}
    tools_res = (responses.get(2) or {}).get("result") or {}
    tools = tools_res.get("tools") or []
    schema_issues = []
    for t in tools:
        if not isinstance(t, dict) or not t.get("name"):
            schema_issues.append("tool missing name")
            continue
        if not t.get("description"):
            schema_issues.append(f"tool '{t['name']}' missing description")
        inp = t.get("inputSchema")
        if not isinstance(inp, dict) or inp.get("type") != "object":
            schema_issues.append(f"tool '{t['name']}' invalid inputSchema")

    score = 100
    if 1 not in responses:
        score -= 40
    if 2 not in responses:
        score -= 30
    if parse_errors:
        score -= min(20, 10 * len(parse_errors))
    if schema_issues:
        score -= min(20, 5 * len(schema_issues))
    if elapsed_ms > 2000:
        score -= 10
    score = max(0, score)

    return {
        "ok": (1 in responses and 2 in responses and not parse_errors and not schema_issues),
        "score": score,
        "latency_ms": elapsed_ms,
        "protocol_version": init_res.get("protocolVersion"),
        "server_info": init_res.get("serverInfo"),
        "tool_count": len(tools),
        "tools": [t.get("name") for t in tools if isinstance(t, dict)],
        "parse_errors": parse_errors,
        "schema_issues": schema_issues,
        "stderr_preview": err.strip()[:300],
    }


def audit_repo(repo_path: str) -> dict[str, Any]:
    root = Path(repo_path).resolve()
    checks = {
        "readme": (root / "README.md").exists(),
        "license": (root / "LICENSE").exists(),
        "skill_md": any(root.glob("skills/*/SKILL.md")) or (root / "SKILL.md").exists(),
        "dockerfile": (root / "Dockerfile").exists(),
        "glama_json": (root / "glama.json").exists(),
        "mcp_json": (root / "mcp.json").exists(),
        "claude_plugin": (root / ".claude-plugin" / "plugin.json").exists(),
        "cursor_plugin": (root / ".cursor-plugin" / "plugin.json").exists(),
        "ci_workflow": any(root.glob(".github/workflows/*.yml")) or any(root.glob(".github/workflows/*.yaml")),
    }
    leaks = []
    for p in root.rglob("*"):
        if not p.is_file() or any(part in {".git", "node_modules", "__pycache__", ".venv"} for part in p.parts):
            continue
        if p.stat().st_size > 512_000:
            continue
        try:
            txt = p.read_text(encoding="utf-8", errors="ignore")
        except Exception:
            continue
        for label, rx in SECRET_PATTERNS:
            if rx.search(txt):
                leaks.append({"file": str(p.relative_to(root)), "type": label})

    weights = {
        "readme": 12, "license": 10, "skill_md": 15, "dockerfile": 12,
        "glama_json": 12, "mcp_json": 12, "claude_plugin": 9, "cursor_plugin": 8, "ci_workflow": 10,
    }
    score = sum(w for k, w in weights.items() if checks[k])
    if leaks:
        score = max(0, score - 40)
    missing = [k for k, v in checks.items() if not v]
    return {
        "repo": str(root),
        "readiness_score": score,
        "glama_ready": checks["dockerfile"] and checks["glama_json"] and not leaks,
        "checks": checks,
        "missing": missing,
        "secret_leaks": leaks,
    }


def serve_mcp() -> None:
    tools = [
        {
            "name": "mcp_probe_stdio",
            "description": "Spawn a local stdio MCP server, benchmark JSON-RPC initialize + tools/list latency, and validate tool schemas.",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "command": {"type": "string", "description": "Shell command to launch the stdio MCP server"},
                    "timeout_s": {"type": "number", "default": 10.0},
                },
                "required": ["command"],
            },
        },
        {
            "name": "mcp_audit_repo",
            "description": "Audit a local MCP server / Agent Skill repository for Glama, Claude, Cursor, CI, and secret-hygiene readiness (0-100 score).",
            "inputSchema": {
                "type": "object",
                "properties": {
                    "repo_path": {"type": "string", "description": "Path to repository directory"},
                },
                "required": ["repo_path"],
            },
        },
    ]
    for raw in sys.stdin:
        raw = raw.strip()
        if not raw:
            continue
        try:
            msg = json.loads(raw)
        except Exception:
            continue
        mid = msg.get("id")
        method = msg.get("method")
        params = msg.get("params") or {}
        if method == "initialize":
            res = {
                "protocolVersion": "2024-11-05",
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "mcp-doctor", "version": VERSION},
            }
        elif method == "tools/list":
            res = {"tools": tools}
        elif method == "tools/call":
            name = params.get("name")
            args = params.get("arguments") or {}
            if name == "mcp_probe_stdio":
                out = probe_stdio(args["command"], float(args.get("timeout_s", 10.0)))
            elif name == "mcp_audit_repo":
                out = audit_repo(args["repo_path"])
            else:
                out = {"error": f"unknown tool: {name}"}
            res = {"content": [{"type": "text", "text": json.dumps(out, indent=2)}]}
        else:
            if mid is None:
                continue
            res = {}
        if mid is not None:
            sys.stdout.write(json.dumps({"jsonrpc": "2.0", "id": mid, "result": res}) + "\n")
            sys.stdout.flush()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="mcp-doctor", description="Zero-dependency MCP Server & Agent Skill Health Auditor.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p1 = sub.add_parser("probe-stdio", help="Benchmark and validate a stdio MCP server command")
    p1.add_argument("command", help="Command string, e.g. 'python3 server.py mcp'")
    p1.add_argument("--timeout", type=float, default=10.0)

    p2 = sub.add_parser("audit-repo", help="Audit an MCP/Skill repo for Glama & secret readiness")
    p2.add_argument("path", nargs="?", default=".")
    p2.add_argument("--min-score", type=int, default=0)

    sub.add_parser("mcp", help="Run mcp-doctor itself as a stdio MCP server")
    args = ap.parse_args(argv)

    if args.cmd == "mcp":
        serve_mcp()
        return 0
    if args.cmd == "probe-stdio":
        res = probe_stdio(args.command, args.timeout)
        print(json.dumps(res, indent=2))
        return 0 if res.get("ok") else 1
    if args.cmd == "audit-repo":
        res = audit_repo(args.path)
        print(json.dumps(res, indent=2))
        if res["secret_leaks"] or res["readiness_score"] < args.min_score:
            return 1
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
