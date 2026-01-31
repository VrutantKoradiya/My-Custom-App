

#week 7 task 6
#Override the core whitelisted method make_delivery_note to add a special_note field. 
#The special_note should be set to “Thank you for your business!” if not already set.
# Sales Invoice


import frappe
from erpnext.accounts.doctype.sales_invoice.sales_invoice import make_delivery_note as core_make_delivery_note

@frappe.whitelist()
def make_delivery_note(source_name,target_doc=None):
      print("custom----------")
            
      
      doc = core_make_delivery_note(source_name,target_doc)
      print(doc)
      if not doc.get("custom_special_note"):
            doc.custom_special_note = "Thank you for your business!"
      return doc