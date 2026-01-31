
import frappe


@frappe.whitelist()
def greet_user(name):
    return f"Hello From Python Code, {name}!"



@frappe.whitelist()
def make_email():
      records = frappe.get_all("REST API")
      for t in records:
            frappe.db.set_value("REST API", t.name, "email", "python@gmail.com")
      return f"gmail python@gmail.com is set to {len(records)} Records"
