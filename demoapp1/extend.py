
import frappe
from erpnext.stock.doctype.item.item import Item



class ABCDcustom(Item):
      def validate(self):
            super.validate()
            frappe.msgprint("Hello from Extend DOctype class")


#this will not work because we need vserion 16+
            
               
