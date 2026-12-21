# mcp-doctor

**Zero-Dependency MCP Server & Agent Skill Health Auditor, Latency Benchmarker & stdio MCP Server**

Spawn and benchmark any local stdio MCP server (JSON-RPC 2.0 handshake latency + tool schema validation) and audit MCP/Skill repos for Glama, Claude, Cursor, CI, and secret-hygiene readiness (0-100 score).

## Install Agent Skill (Claude Code / Cursor / Hermes / OpenClaw)
```bash
npx skills add chaladshop/mcp-doctor --skill mcp-doctor
```

## Quick Start (Zero External Python Dependencies)
```bash
python3 mcp_doctor.py probe-stdio "python3 mcp_doctor.py mcp"
python3 mcp_doctor.py audit-repo . --min-score 80
```

## Run as stdio MCP Server
```bash
python3 mcp_doctor.py mcp
```

## Pro Pack & Suite
- 🚀 Launch Special: use code **`LAUNCH20`** at Stripe Checkout for **20% OFF**!
- **mcp-doctor Pro Audit Pack ($19 one-time):** https://buy.stripe.com/eVq14marjeykeuS8OscjS05
- **All-Access Suite Bundle ($39 — all 6 Pro Packs):** https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02
- **Chaladshop AI Tools Hub:** https://www.chaladshop.store
