// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.ui.form.on("All Field", {
	rating(frm) {
         frappe.msgprint(frm.doc.rating)
	},
      pass(frm){
            frappe.msgprint(frm.doc.pass)
      }
});
