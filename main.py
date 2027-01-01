import tkinter as tk
from tkinter import ttk
from pathlib import Path
from function import *
from ui import *
from database import *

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

frame1 = ttk.Frame(root, width=500, height=300)
frame1.pack()
frame1.pack_propagate(False)
dashboard = ttk.Label(frame1, text="DASHBOARD", font="Arial 20", foreground="Red")
dashboard.pack()
subframe1 = ttk.Frame(frame1, width=250, height=300 )
subframe1.pack(side='left')
subframe1.pack_propagate(False)
display_data("Total Vehicals",subframe1, "vehicals")
display_data2("Available Vehicals",subframe1,"vehicals","Availability", "Available")
display_data("Total Drivers", subframe1, "drivers")
display_data2("Available Drivers",subframe1,"drivers","Availability", "Available")
display_data("Total Shipments", subframe1, "shipment")
display_data2("Pending Shipments",subframe1,"shipment","Status", "Pending")
display_data2("Completed Shipments",subframe1,"shipment","Status", "Completed")


subframe2 = ttk.Frame(frame1, width=170, height=300 )
subframe2.pack(side="right")
subframe2.pack_propagate(False)


vehicals = ttk.Button(subframe2, text="Vehicals", width=20, command= lambda: Interface(root, "VEHICALS", "Add new Vehical", "Update details", frame1, New_vehical))
vehicals.pack(side="top",pady=12)

drivers = ttk.Button(subframe2, text="Drivers", width=20, command= lambda: Interface(root, "DRIVERS", "Add new Driver", "Update details", frame1))
drivers.pack(side="top",pady=12)

shipments = ttk.Button(subframe2, text="Shipments", width=20,  command= lambda: Interface(root, "SHIPMENT", "Add new Shipment", "Update details", frame1))
shipments.pack(side="top",pady=12)

root.mainloop()