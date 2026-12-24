"""Local mouse demo; no clicks on unrelated applications."""
import tkinter as tk
from tkinter import messagebox
import pyautogui

root = tk.Tk()
root.title("Freefall Connect - Mouse Test")
root.geometry("420x240")
root.attributes("-topmost", True)
label = tk.Label(root, text="Waiting for test", font=("Arial", 16))
label.pack(pady=25)
def clicked():
    label.config(text="PASS: mouse click received")
    print("PASS: mouse click received", flush=True)
button = tk.Button(root, text="TEST TARGET", command=clicked, width=24, height=3)
button.pack()
def run():
    if not messagebox.askyesno("Freefall Connect", "Allow one automated click on the test button?", default="no", parent=root):
        print("DECLINED", flush=True)
        root.destroy()
        return
    root.lift()
    root.focus_force()
    root.update_idletasks()
    x = button.winfo_rootx() + button.winfo_width() // 2
    y = button.winfo_rooty() + button.winfo_height() // 2
    if root.winfo_containing(x, y) != button:
        print("ABORT: target not visible", flush=True)
        return
    pyautogui.FAILSAFE = True
    pyautogui.moveTo(x, y, duration=0.5)
    pyautogui.click()
root.after(1000, run)
root.after(90000, root.destroy)
root.mainloop()
