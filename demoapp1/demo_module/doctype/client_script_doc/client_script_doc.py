# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ClientScriptDoc(Document):
	pass



# #code for frappe.call() //here frappe.call() always call from class outside the class.... 
@frappe.whitelist()
def say_hellow(msg):
	import time
	time.sleep(3)
	#frappe.msgprint(msg)
	frappe.msgprint("kem cho patil")
	
	#frappe.msgprint(msg)
	return "Hello from client script .py file"




	