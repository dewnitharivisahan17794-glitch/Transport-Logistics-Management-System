import tkinter as tk
from tkinter import ttk
import sqlite3
from pathlib import Path
from database import *
from tkinter import messagebox
main_dir = Path(__file__).resolve().parent
database = main_dir / "database.db"


def display_data(lable,subframe2,DB):
    connection = sqlite3.connect(database)
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute(f"SELECT COUNT(*) FROM {DB}" )
    total = c.fetchone()[0]

    label = ttk.Label(subframe2, text=f"{lable} = {total}")
    label.pack(side='top', pady=5, padx=50, anchor="w")

def display_data2(lable,subframe2,DB, F1, F2):
    connection = sqlite3.connect(database)
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute(f"SELECT COUNT(*) FROM {DB} WHERE {F1} = ?", (F2,) ) # for the WHERE avaliability = availible
    total = c.fetchone()[0]

    label = ttk.Label(subframe2, text=f"{lable} = {total}")
    label.pack(side='top', pady=5, padx=50, anchor="w")

def Interface(root, name, button_name1, button_name2, frame1, function1):
    frame1.pack_forget()
    frame2 = ttk.Frame(root, width=500, height=300)
    frame2.pack()
    frame2.pack_propagate(False)
    lable1 = ttk.Label(frame2, text= name, font="Arial 20", foreground="Red")
    lable1.pack()
    button1 = ttk.Button(frame2, text= button_name1, width= 20, command = function1)
    button1.pack(side="top", pady= 12)
    button1 = ttk.Button(frame2, text= button_name2, width= 20) #command = function2)
    button1.pack(side="top", pady= 12)

    def pack():
        frame2.pack_forget()
        frame1.pack()
    back = ttk.Button(frame2, text="Back", command= pack)
    back.pack(side="bottom", anchor="w")

def entry_field(enter_here, place, var):
    entry = ttk.Entry(place, textvariable=var, font=("Arial", 10))

    if not var.get():
        var.set(enter_here)
        entry.config(foreground="gray")

    def focus_in(event):
        if var.get() == enter_here:
            var.set("")
            entry.config(foreground="black")

    def focus_out(event):
        if not var.get():
            var.set(enter_here)
            entry.config(foreground="gray")

    entry.bind("<FocusIn>", focus_in)
    entry.bind("<FocusOut>", focus_out)

    entry.pack(padx=20, pady=12, fill="x")
    return entry

def empty(vehicle_type, *variables):
    for var in variables:
        var.set("")

    vehicle_type.set("Select Vehical Type")

def function3(vehical_ID, Rg_Num, Type, capacity_kg):
    if messagebox.askyesnocancel("Confirm Submission", "Are you sure you want to save this vehicle?"):
        V_newrow(vehical_ID, Rg_Num, Type, capacity_kg)

        messagebox.showinfo("Success", "Vehicle added successfully!")



     