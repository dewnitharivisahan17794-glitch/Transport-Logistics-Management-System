🚀 Project 4 — Transport & Logistics Management System
Application type: Desktop GUI
Framework: Python Tkinter
Data storage: SQLite (recommended) or JSON
Difficulty: Intermediate
🎯 Project Overview
Develop a desktop application to manage a small transportation company.

The system should allow users to manage vehicles, drivers, shipments and delivery records.
1. Dashboard
Create a main dashboard displaying:
- Total Vehicles
- Total Drivers
- Total Shipments
- Pending Deliveries
- Completed Deliveries
2. Vehicle Management
Users should be able to:
- Add new vehicles.
- Update vehicle details.
- Delete vehicles.
- Search vehicles.
Vehicle information:
- Vehicle ID
- Registration Number
- Vehicle Type
- Maximum Capacity (kg)
- Availability Status
3. Driver Management
Manage driver information:
- Driver ID
- Driver Name
- Contact Number
- Driving Licence Number
- Assigned Vehicle
- Availability Status
4. Shipment Management
Users should be able to create and manage shipments.

Requirements:
- Shipment ID
- Customer Name
- Pickup Location
- Delivery Location
- Shipment Weight
- Assigned Vehicle
- Assigned Driver
- Shipment Date
- Delivery Status
Delivery statuses:
- Pending
- In Transit
- Delivered
- Cancelled
5. Search & Filtering
Implement:
- Search by Shipment ID.
- Search by Customer Name.
- Filter by Delivery Status.
- Filter by Vehicle Registration Number.
6. Reports & Statistics
Display:
- Total completed deliveries.
- Total pending deliveries.
- Vehicle utilization.
- Total shipment weight.
- Most frequently used vehicle.
7. Validation Requirements
- IDs must be unique.
- Required fields cannot be empty.
- Shipment weight cannot exceed vehicle capacity.
- A vehicle cannot be assigned to multiple active shipments.
- An unavailable driver cannot be assigned.
- Contact numbers must be validated.
⭐ Bonus Requirements
After completing the basic application:
1. Add SQLite database integration.
2. Generate shipment reports in PDF.
3. Add graphical charts using Matplotlib.
4. Add login and registration functionality.
5. Create a delivery performance dashboard.
6. Add CSV export functionality.