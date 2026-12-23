# mcp-doctor

[![mcp-doctor 29s narrated HD demo](https://www.chaladshop.store/demos/media/demo-mcp-doctor.gif)](https://www.chaladshop.store/demos/media/demo-mcp-doctor.mp4)

> 🎬 **[Watch the 29-second narrated 1280×720 HD demo (with audio) ↗](https://www.chaladshop.store/demos/media/demo-mcp-doctor.mp4)** · **[Live Storefront & SHA-256 Manifest](https://www.chaladshop.store/)**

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

<!-- CHALADSHOP-10-SUITE -->
---

## Part of the Chaladshop 10-Tool Local-First AI Agent Suite

Explore all **10 MIT open-core CLI tools & stdio MCP servers** (including the new **[`agent-vault-kit`](https://github.com/chaladshop/agent-vault-kit)** zero-trust 2FA/cookie vault kit):
- **Full Directory & Live CLI Specimen:** [https://www.chaladshop.store](https://www.chaladshop.store)
- **All 10 Pro Packs Bundle ($39 one-time — $200 value, use `LAUNCH20` for 20% off → $31.20):** [Unlock All-Access Suite](https://buy.stripe.com/4gM7sK0QJ4XKbiG2q4cjS02)
- **Free 10-Tool AI Agent Cheat Sheet:** [Get Free Kit](https://www.chaladshop.store/#free-kit)
