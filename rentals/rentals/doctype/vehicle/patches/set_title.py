import frappe

def execute():
    vehicle = frappe.db.get_all("vehicle",pluck="name")
    for v in vehicle:
        vehicle = frappe.get_doc("vehicle",v)
        vehicle.set_title()
        vehicle.save()
    frappe.db.commit()    