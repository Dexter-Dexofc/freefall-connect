# Architecture
Alpha: local MCP stdio server, Windows interactive session, explicit approval for every screenshot and click. No network listener, shell, persistence, file transfer or unattended control.
Next: desktop consent UI, keyboard actions with previews, emergency stop, window identity validation, tests on Windows, then authenticated remote transport with short-lived sessions and revocation. Validate ChatGPT client support before exposing any remote tools.
Freefall is an inspiration; no upstream code has been imported yet. Audit upstream Windows implementation and license before reuse.
