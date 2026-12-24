# First test
On the authorized Windows computer, clone the private repo using your own GitHub credentials. Review the source and installer. Run installer/install.ps1 and installer/diagnose.ps1.
Use a local MCP-capable client with stdio command pointing to the absolute path of .venv/Scripts/python.exe and args ["-m","freefall_connect.server"]. Reload the client.
1. Call status and verify response.
2. Open a blank Notepad window with no sensitive data. Request screenshot; approve locally only if intended.
3. Request one click in the blank Notepad editing area using coordinates from the screenshot. Approve locally and verify visually.
4. Decline a subsequent screenshot request and verify no image is returned.
Record client version, OS, results and errors. Never share credentials.
ChatGPT Web remote connection is not implemented; this test validates only the local MCP prototype.
