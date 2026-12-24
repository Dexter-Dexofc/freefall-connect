"""Local-only MCP prototype. Every desktop operation requires local consent."""
import io
import sys
from mcp.server.fastmcp import FastMCP, Image

mcp = FastMCP("Freefall Connect")

def approve(description: str):
    if sys.platform != "win32":
        raise RuntimeError("Windows interactive desktop required")
    import tkinter as tk
    from tkinter import messagebox
    root = tk.Tk()
    root.withdraw()
    root.attributes("-topmost", True)
    try:
        if not messagebox.askyesno("Freefall Connect — autorização local", description, default="no", parent=root):
            raise PermissionError("Local user declined")
    finally:
        root.destroy()

def desktop():
    import pyautogui
    pyautogui.FAILSAFE = True
    pyautogui.PAUSE = 0.2
    return pyautogui

@mcp.tool()
def status() -> str:
    """Report local prototype status without accessing desktop."""
    return "Local stdio prototype; each desktop action requires consent."

@mcp.tool()
def screenshot() -> Image:
    """Capture primary desktop after explicit local consent."""
    approve("Compartilhar uma captura da tela com o cliente conectado?")
    with desktop().screenshot() as frame, io.BytesIO() as buf:
        frame.save(buf, format="PNG")
        return Image(data=buf.getvalue(), format="png")

@mcp.tool()
def click(x: int, y: int) -> str:
    """Click one primary-screen coordinate after local consent."""
    approve(f"Autorizar um clique na posição ({x}, {y})?")
    d = desktop()
    if not d.onScreen(x, y):
        raise ValueError("Coordinate outside primary screen")
    d.click(x, y)
    return "Click executed"

def main():
    mcp.run(transport="stdio")

if __name__ == "__main__":
    main()
