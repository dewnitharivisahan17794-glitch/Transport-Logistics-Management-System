import tkinter as tk
from tkinter import ttk
from pathlib import Path
from ui import dashboard

base_dir = Path(__file__).resolve().parent
image_dir = base_dir / "d-dock.ico"
root = tk.Tk()
root.title("D-dock")
root.iconbitmap(image_dir)
width = 500
Height = 300
#center window
screenwidth = root.winfo_screenwidth()
screenheight = root.winfo_screenheight()
left= int(screenwidth/2  - width/2)
top= int(screenheight/2 - Height/2)
#root.resizable(True, False)
root.geometry(f'{width}x{Height}+{left}+{top}')
dashboard(root)
