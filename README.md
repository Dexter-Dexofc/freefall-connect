# Freefall Connect

Agent-first Windows desktop bridge for AI clients. Experimental alpha. MIT licensed.

## Install with an AI agent

Send this repository URL to an AI client with authorized local terminal access:

`https://github.com/Dexter-Dexofc/freefall-connect`

Suggested prompt:

> Read README.md, AGENTS.md and skills/install/SKILL.md. Review the source, request my authorization, detect my Windows and Python versions, install Freefall Connect in an isolated environment, configure a supported local MCP client and run the smoke test. Report any missing permissions or unsupported integration instead of bypassing them.

A link alone cannot grant computer access. ChatGPT Web requires an independently authorized local bridge, such as Desktop Commander, for assisted installation. Direct registration of Freefall tools in ChatGPT Web has not been implemented or verified. Other local coding agents may work if they support local terminal access and stdio MCP.

## Requirements

- Windows with an interactive desktop.
- Git and Python 3.11 or 3.13 (tested).
- Internet access for dependencies and repository access.
- Explicit user authorization and a compatible local MCP client.
- No administrator privileges or AI API key required by Freefall itself.

## Manual installation

In PowerShell, review the repository and installer before running commands. The existing installer specifically requires Python 3.11. For Python 3.13, use the equivalent isolated setup below.

```powershell
git clone https://github.com/Dexter-Dexofc/freefall-connect.git
cd freefall-connect
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe tests/smoke_mcp.py
```

Use Python 3.11 instead if appropriate. See [installation instructions](docs/INSTALL.md) and [stdio configuration example](configs/stdio.example.json). Configure the client with the absolute path to the environment Python and the module `freefall_connect.server`.

## How it works

AI client → authorized local terminal bridge (optional installation aid) → local stdio MCP server → consent-protected desktop actions.

The server exposes status, screenshot and click. Each screenshot and click currently requires local approval. PyAutoGUI provides desktop interaction. No public network endpoint is required. Keep credentials in the respective client, never in this repository.

## Verified status

- Windows local MCP handshake and status call passed.
- GitHub Actions tests passed on Python 3.11 and 3.13.
- Mouse demo available in tests/mouse_demo.py; interactive result not yet confirmed.
- Screenshot and MCP click end-to-end validation pending.
- Keyboard control, task-scoped consent, automatic client registration, signed installer and universal link-only installation are planned, not implemented.
- No official ChatGPT plugin listing or upstream Freefall code imported.

## Contribute

Read [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), [privacy policy](docs/PRIVACY.md) and [roadmap](docs/ROADMAP.md). Submit pull requests and sanitized bug reports. Do not include personal data, credentials or private screenshots. Preserve consent and emergency-stop safeguards.
