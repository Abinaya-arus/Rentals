# Copyright (c) 2026, irfan  and contributors
# For license information, please see license.txt


from frappe.website.website_generator import WebsiteGenerator

class vehicle(WebsiteGenerator):
    def before_save(self):
        self.set_title()

    def set_title(self):
        self.title = f"{self.make} {self.model},{self.year}"