# Copyright (c) 2026, irfan  and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document

class Driver(Document):
    def validate(self):
        first = self.first_name or ""
        last = self.last_name or ""
        self.full_name = f"{first} {last}".strip()
