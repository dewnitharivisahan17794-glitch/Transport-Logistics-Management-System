import sqlite3
connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
connection.execute("PRAGMA foreign_keys = ON")
c = connection.cursor()

c.execute("""CREATE TABLE IF NOT EXISTS vehicals(
vehical_ID INTEGER PRIMARY KEY,
Rg_Num TEXT,
Type TEXT,
Capacity_kg REAL,
Availability TEXT)""")

# vehical_ID INTEGER PRIMARY KEY allowes to rowid = vehical_ID

c.execute("""CREATE TABLE IF NOT EXISTS drivers(
driver_ID INTEGER PRIMARY KEY,
driver_Name TEXT,
contact_Num TEXT,
licence_Num TEXT,
Availability TEXT,
Assigned_Vehical INTEGER,
FOREIGN KEY (Assigned_Vehical)
REFERENCES vehicals(vehical_ID))""")

# usage of the foreign key

c.execute("""CREATE TABLE IF NOT EXISTS shipment(
shipment_ID INTEGER PRIMARY KEY,
customer_Name TEXT,
pickup TEXT,
drop_off TEXT,
weight_kg REAL,
Date TEXT,
Status TEXT,
Assigned_Vehical INTEGER,
Assigned_Driver INTEGER,
FOREIGN KEY (Assigned_Vehical)
    REFERENCES vehicals(vehical_ID),
FOREIGN KEY (Assigned_Driver)
    REFERENCES drivers(driver_ID))""")

connection.commit()
connection.close()


def V_newrow(vehical_ID, Rg_Num, Type, capacity_kg):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("INSERT INTO vehicals (vehical_ID, Rg_Num, Type, Capacity_kg) VALUES (?,?,?,?)",
                                                      (vehical_ID, 
                                                       Rg_Num, 
                                                       Type, 
                                                       capacity_kg) )
    connection.commit()
    connection.close()

def D_newrow(Driver_ID, Name, contact_Num, Licence_Num, Assign_vehical):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("INSERT INTO drivers (driver_ID, driver_Name, contact_Num, licence_Num, Assigned_Vehical) VALUES (?,?,?,?,?)",
                                                       (Driver_ID,
                                                        Name, 
                                                        contact_Num, 
                                                        Licence_Num, 
                                                        Assign_vehical) )
    connection.commit()
    connection.close()

def S_newrow(Shipment_ID, customer_Name, pickup, drop_off, weight, Assign_vehical, Assign_Driver, Date):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("INSERT INTO shipment (shipment_ID, customer_Name, pickup, drop_off, weight_kg, Date, Assigned_Vehical, Assigned_Driver) VALUES (?,?,?,?,?,?,?,?)",
                                                             (Shipment_ID, 
                                                              customer_Name, 
                                                              pickup, 
                                                              drop_off, 
                                                              weight,
                                                              Date, 
                                                              Assign_vehical, 
                                                              Assign_Driver, ) )
    connection.commit()
    connection.close()

def V_Update(vehical_ID, Rg_Num, Type, capacity_kg, Availability):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("""Update vehicals
                SET Rg_Num = ?,
                Type = ?,
                capacity_kg = ?,
                Availability = ?
                WHERE vehical_ID = ?""",
            ( Rg_Num, Type, capacity_kg, Availability, vehical_ID) )
    connection.commit()
    connection.close()

def D_Update(Driver_ID, Name, contact_Num, Licence_Num, Assign_vehical, Availability):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("""Update drivers
                SET driver_Name = ?,
                contact_Num = ?,
                licence_Num = ?,
                Availability = ?,
                Assigned_Vehical = ?
                WHERE driver_ID = ?""",
            (Name, contact_Num, Licence_Num, Availability,  Assign_vehical, Driver_ID ) )
    connection.commit()
    connection.close()

def S_Update(Shipment_ID, customer_Name, pickup, drop_off, weight, Assign_vehical, Assign_Driver, Date, Status):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("""Update shipment
                SET customer_Name = ?,
                pickup = ?,
                drop_off = ?,
                weight_kg = ?,
                Date = ?,
                Status = ?,
                Assigned_Vehical = ?,
                Assigned_Driver = ?
                WHERE shipment_ID = ?""",
            (customer_Name, pickup, drop_off, weight, Date, Status, Assign_vehical, Assign_Driver, Shipment_ID) )
    connection.commit()
    connection.close()

def V_Delete(vehical_ID):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("DELETE FROM vehicals WHERE vehical_ID = ? ", (vehical_ID,))
    connection.commit()
    connection.close()

def D_Delete(Driver_ID):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("DELETE FROM drivers WHERE driver_ID = ? ", (Driver_ID,))
    connection.commit()
    connection.close()

def S_Delete(Shipment_ID):
    connection = sqlite3.connect(r"C:\Users\USER\OneDrive\Documents\GitHub\Transport & Logistics Management System\database.db")
    connection.execute("PRAGMA foreign_keys = ON")
    c = connection.cursor()
    c.execute("DELETE FROM shipment WHERE shipment_ID = ? ", (Shipment_ID,))
    connection.commit()
    connection.close()