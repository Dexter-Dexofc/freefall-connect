# Installation (experimental)
Clone the authorized repository on Windows. Install Python 3.11 from a trusted source. Review installer/install.ps1 and pyproject.toml, then run .\installer\install.ps1 in PowerShell. No administrator privileges required by design; not yet tested on Windows.
For a local MCP client, configure stdio command as the absolute path to .venv\Scripts\python.exe with arguments -m freefall_connect.server. Consult the client's current documentation and preserve existing configuration. Restart/reload the client and call status. Do not expose stdio over a public network.
ChatGPT Web: not supported by this prototype. Remote integration requires a separate verified authenticated transport and account eligibility.
Uninstall: disconnect the MCP entry in your client, stop the process and remove the project-local .venv after reviewing its path.
