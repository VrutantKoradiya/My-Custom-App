
//WEEK 5 CUSTOMER TASK TO REMOVE BUTTON
frappe.ui.form.on('Customer', {
      refresh: function(frm) {
            frm.trigger("my_custom_code");
      },
      my_custom_code: function(frm){
            frm.remove_custom_button("Get Customer Group Details", "Actions"); //butoon is removed from Customer Dcotype
            // frappe.msgprint("Check button is remove or not ?")

            // Make field read-only
        frm.set_df_property("custom_customer_group_count", "read_only", 1);
        // Ensure it is visible
        frm.set_df_property("custom_customer_group_count", "hidden", 0);

        
      },

      after_save: function(frm) {
            if (frm.doc.customer_primary_address) {
               
                frappe.msgprint(frm.doc.primary_address)
                           
        }
  
     
      }
  });








  