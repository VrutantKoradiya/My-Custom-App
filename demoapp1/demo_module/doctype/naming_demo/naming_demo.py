# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

from datetime import datetime

import frappe
from frappe.model.document import Document
from frappe.model.naming import make_autoname


class NamingDemo(Document):
    
# htis autoname methos is used for naming opotions which is set by script ..... .
# only select by script option dont add anything inside the naming_series: field....	because here we use autoname() method .
    def autoname(self):
        # Take first 3 letters of name1 (or XXX if empty)
        name_prefix = (self.name1 or "XXX")[:3].upper()

        # Current date
        date_str = datetime.now().strftime("%Y%m%d")

        # Make autoname with 3-digit sequence
        # Important: the dot before ### is required for sequence increment
        self.name = make_autoname(f"{name_prefix}-{date_str}-.###")

        frappe.msgprint(f"Generated name: {self.name}")






