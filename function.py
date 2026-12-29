import tkinter as tk
from tkinter import ttk
import sqlite3
from pathlib import Path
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

    