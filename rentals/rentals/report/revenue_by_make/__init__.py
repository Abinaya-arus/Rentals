import frappe
from collections import defaultdict

def execute(filters=None):
    columns = [
        {
            "label": "Vehicle Make",
            "fieldname": "make",
            "fieldtype": "Data",
            "width": 200
        },
        {
            "label": "Total Revenue",
            "fieldname": "total_revenue",
            "fieldtype": "Currency",
            "width": 150
        }
    ]

    data = []

    result = defaultdict(float)

    bookings = frappe.get_all(
        "Ride Booking",
        filters={"docstatus": 1},
        fields=["vehicle", "total_amount"]
    )

    for b in bookings:
        make = frappe.db.get_value("Vehicle", b.vehicle, "make")
        if make:
            result[make] += b.total_amount or 0

    # ✅ CONVERT dict → list of dicts
    for make, amount in result.items():
        data.append({
            "make": make,
            "total_revenue": amount
        })

    # ✅ MUST return (columns, data)
    return columns, data
