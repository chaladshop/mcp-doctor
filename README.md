# mcp-doctor

[![CI](https://github.com/chaladshop/mcp-doctor/actions/workflows/ci.yml/badge.svg)](https://github.com/chaladshop/mcp-doctor/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Official MCP Registry](https://img.shields.io/badge/MCP_Registry-store.chaladshop.www%2Fai--tools-0f172a)](https://registry.modelcontextprotocol.io/v0/servers?search=chaladshop)

[![mcp-doctor 29s narrated HD demo](https://www.chaladshop.store/demos/media/demo-mcp-doctor.gif)](https://www.chaladshop.store/demos/media/demo-mcp-doctor.mp4)

> 🎬 **[Watch the 29-second narrated 1280×720 HD demo (with audio) ↗](https://www.chaladshop.store/demos/media/demo-mcp-doctor.mp4)** · **[Live Storefront & SHA-256 Manifest](https://www.chaladshop.store/)**

**Zero-Dependency MCP Server & Agent Skill Health Auditor, Latency Benchmarker & stdio MCP Server**

Spawn and benchmark any local stdio MCP server (JSON-RPC 2.0 handshake latency + tool schema validation) and audit MCP/Skill repos for Glama, Claude, Cursor, CI, and secret-hygiene readiness (0-100 score).

<!-- LIVE-MCP-START -->
## Try Live MCP (Zero Install)

Test the hosted Chaladshop MCP server directly in Claude Code, Cursor, or any Streamable HTTP MCP client — **no local install required** (listed in the [Official MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=chaladshop) as `store.chaladshop.www/ai-tools`):

```bash
claude mcp add --transport http chaladshop https://www.chaladshop.store/mcp
```

Or add to your Cursor / MCP client config (`https://www.chaladshop.store/mcp`, Streamable HTTP):

```json
{
  "mcpServers": {
    "chaladshop": {
      "type": "http",
      "url": "https://www.chaladshop.store/mcp"
    }
  }
}
```

Hosted tools: `estimate_context_tokens`, `audit_skill_markdown`, `calculate_storefront_fees`, `list_chaladshop_mit_tools`.
<!-- LIVE-MCP-END -->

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

<!-- CHALADSHOP-10-SUITE -->
---

## Part of the Chaladshop 11-Tool Local-First AI Agent Suite

Explore all **11 MIT open-core CLI tools & stdio MCP servers** plus our hosted Streamable HTTP MCP endpoint (`https://www.chaladshop.store/mcp`, Official MCP Registry: `store.chaladshop.www/ai-tools`):
- **GitHub Studio & All 11 Repos:** [github.com/chaladshop](https://github.com/chaladshop)
- **Full Directory & Live CLI Specimen:** [www.chaladshop.store](https://www.chaladshop.store)
- **All-Access Pro Suite Bundle ($39 one-time — use `LAUNCH20` for 20% off → $31.20):** [Unlock All-Access Suite](https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02)
- **Free AI Agent Cheat Sheet:** [Get Free Kit](https://www.chaladshop.store/#free-kit)

If this saves you time or fees, a star helps other developers find it.
