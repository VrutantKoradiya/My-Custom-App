# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
from frappe.query_builder.utils import DocType


class DocumentAPIDoc(Document):
	pass
	#this is only for run_method event ...  
	# def validate(self):
	# 	frappe.msgprint("hello run_method .... called")


@frappe.whitelist()
def say_hello(name):
	#frappe.msgprint("done dona done")
	return f"Hello {name}!"