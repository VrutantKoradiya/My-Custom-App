// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.ui.form.on("Scheduler Job Doc", {
	validate(frm) {
            frappe.call({
                  method: "demoapp1.api.backgroundjob",
                  callback: function(r) {
                      
                      console.log(r.message)
                  }
              });

              
                
	}
});
