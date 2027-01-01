import tkinter as tk
from tkinter import ttk
from pathlib import Path
from function import *

def New_vehical():
    subwindow1= tk.Toplevel()
    subwindow1.title("Add New Vehical")
    subwindow1.geometry("400x400")
    base_dir = Path(__file__).resolve().parent
    image_dir = base_dir / "d-dock.ico"
    subwindow1.iconbitmap(image_dir)
    Vehical_ID = tk.StringVar(master=subwindow1)
    Rg_Num = tk.StringVar(master=subwindow1)
    Type = tk.StringVar(master=subwindow1)
    Capacity = tk.StringVar(master=subwindow1)
    frame3 = ttk.Frame(subwindow1, width=400, height=400)
    frame3.pack()
    frame3.pack_propagate()
    lable = ttk.Label(frame3, text = "Add New Vehical", font="Arial 20", foreground="Red")
    lable.pack()
    entry_field("Vehical ID", frame3, Vehical_ID)
    entry_field("Register Number", frame3, Rg_Num)
    combo = ttk.Combobox(frame3, values= ("Bike", "threewheel", "lorry", "truck"), textvariable= Type, state="readonly")
    combo.pack(padx=20, anchor="center", pady=20)
    combo.set("Select Vehical Type")
    entry_field("Capacity", frame3, Capacity)
    submit = ttk.Button(frame3, text="Submit", command=lambda:function3(Vehical_ID.get(), Rg_Num.get(), Type.get(), Capacity.get()))
    submit.pack(side="left", anchor="w", pady=40)
    Empty = ttk.Button(frame3, text="Empty", command=lambda:empty(Type, Vehical_ID, Rg_Num, Capacity))
    Empty.pack(side="right", anchor="n", pady=40)

