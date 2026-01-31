// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.ui.form.on("Document API Doc", {





      //22. frm.trigger

      //first we have custom event
      my_custom_event: function (frm) {
            frappe.msgprint("Custom event triggered!");
      },




      setup(frm) {
            //#Form Api


            //1. frm.set_value

            // //basic way
            // frm.set_value("name1", "Dipen");
            // frm.set_value("email", "Dipen@example.com");
            // frm.set_value("gender", "Male");
            // frm.set_value("phone", "1234567890");

            // //set multiple at once
            // frm.set_value({
            //       name1: 'bhushan',
            //       email: 'bhushan@gmail.com'
            // })

            // //callback function
            // frm.set_value('email', 'janki@gmail.com')
            //       .then(() => {
            //             frappe.msgprint("value is seted")// do something after value is set
            //       })















      },
      refresh(frm) {
            // //2. frm.refresh 
            // frm.add_custom_button("Set Gender & Reload", function() {
            //       frm.set_value({gender: "Male",name1:"Krisha"});
            //       frm.refresh();
            //   });




            // //3. frm.save 
            // frm.add_custom_button("Auto Save", function () {
            //       frm.set_value("name1", "Bhavya");
            //       frm.save();  // save after setting the value
            // });

            // frm.save();           // Save the document (like clicking Save)
            // frm.save('Submit');   // Submit the document (like clicking Submit)
            // frm.save('Cancel');   // Cancel the document (like clicking Cancel)  
            // frm.save('Update');   // Update the document after submission




            //5. frm.email_doc
            // frm.add_custom_button("Send Email", function () {
            //       // frm.email_doc();


            //       //another way
            //       frm.email_doc(`Hello ${frm.doc.name1}`); //this will print in message box
            // });


            // //6. frm.reload_doc >>>>>>>>
            // frm.add_custom_button("Reload Document", function() {
            //       frm.reload_doc();
            //   });



            // //7. frm.refresh_field 
            // frm.add_custom_button("refresh field", function() {
            //       frm.set_value({email: "nakrani@example.com",name1:"rohan"});
            //       // frm.refresh_field("email");  // refresh email field only
            //       frm.refresh_field("email","name1"); 
            //   });


            // //8. frm.is_dirty   
            // frm.add_custom_button("Check Changes(is_dirty())", function() {
            //       if (frm.is_dirty()) {
            //           frappe.msgprint("You have unsaved changes!");
            //       } else {
            //           frappe.msgprint("No changes to save.");
            //       }
            //   });



            // //9. frm.dirty
            // frm.add_custom_button("Change Name & Mark Dirty", function() {
            //       frm.set_value("name1", "Hardik Joshi");
            //       frm.dirty();  // mark form as having unsaved changes

            //   });





            //10. frm.is_new 
            // frm.add_custom_button("Check New", function() {
            //       if (frm.is_new()) {
            //           frappe.msgprint("This is a new document!");
            //       } else {
            //           frappe.msgprint("This document already exists.");
            //       }
            //   });





            // //11. frm.set_intro
            // frm.set_intro("pela ke majama.... pachi sambhad ,Please fill all required fields before saving.", "orange");

            // //
            // //also set dynamically based on field values < written in email event 






            // //12. frm.add_custom_button 
            // //basic
            // frm.add_custom_button("Say Hello", function() {
            //       frappe.msgprint("Hello Vrutant!");
            //   });

            // //grouping
            // frm.add_custom_button("say bye", function() { frappe.msgprint("bye")} ,"Actions");
            // frm.add_custom_button("say love you", function() { frappe.msgprint("love you")} ,"Actions");
            // frm.add_custom_button("say hate you", function() { frappe.msgprint("hate you")} ,"Actions");






            // //13. frm.change_custom_button_type
            // // Add a button first
            // frm.add_custom_button("Save & Notify", function () {
            //       frappe.msgprint("Saved!");
            //   });

            // a= frm.change_custom_button_type("Save & Notify",null,"danger");
            // if (a){
            //       frappe.msgprint("button type changed")
            // }else{
            //       frappe.msgprint("not changed")  
            // }





            // //14. frm.remove_custom_button

            // // Add a button
            // frm.add_custom_button("Temporary Button", function () {
            //       frappe.msgprint("Hello!");
            // });
            // frappe.msgprint("Button added");

            // // Remove it immediately
            // frm.remove_custom_button("Temporary Button");
            // frappe.msgprint("Button removed");





            //15. frm.set_df_property

            // // Make email field read-only
            // frm.set_df_property("email", "read_only", true);

            // // Make phone field required
            // frm.set_df_property("phone", "reqd", true);

            // // Hide gender field
            // frm.set_df_property("gender", "hidden", true);



            //  //16.frm.toggle_enable
            // // Enable phone field only if name1 is filled
            // frm.toggle_enable("phone", !!frm.doc.name1);
            // //here Single ! → reverses the truthiness of the value: if  "Krisha" → false (because it has a value) "" → true (because it’s empty)
            // //Double !! → negates it again, converting it to true boolean : "Krisha" → true "" → false null / undefined → false

            // //so inshort , ! = “not” , !! = “convert to boolean”

            // // Enable multiple fields dynamically
            // frm.toggle_enable(["email", "gender"], frm.doc.name1 === "Krisha");





            // //17. frm.toggle_reqd
            // // Make phone mandatory only if name1 is filled
            // frm.toggle_reqd("phone", !!frm.doc.name1);

            // // Make email and gender mandatory only if name1 is "Krisha"
            // frm.toggle_reqd(["email", "gender"], frm.doc.name1 === "Krisha");





            // //18. frm.toggle_display
            // // Show phone field only if name1 is filled
            // frm.toggle_display("phone", !!frm.doc.name1);

            // // Show email and gender only if name1 is "Krisha"
            // frm.toggle_display(["email", "gender"], frm.doc.name1 === "Krisha");



            // //19. frm.set_query
            // frm.set_query("customer", function () {
            //       return {
            //             filters: {
            //                   status: "Active"
            //             }
            //       };
            // });
            // //When the user clicks the customer field, only customers with status = Active are shown

            // //Another Example with Dynamic Filter
            // frm.set_query("customer", function () {
            //       return {
            //             filters: {
            //                   territory: frm.doc.territory
            //             }
            //       };
            // });

            // //1️⃣ Show only customers whose territory is set to India
            // frm.set_query('customer', () => {
            //       return {
            //             filters: {
            //                   territory: 'India'
            //             }
            //       }
            // });

            // //2️⃣ Show customers whose territory is any of India, Nepal, Japan
            // frm.set_query('customer', () => {
            //       return {
            //             filters: {
            //                   territory: ['in', ['India', 'Nepal', 'Japan']]
            //             }
            //       }
            // });

            // //3️⃣ Set filters for Link field item_code in a Child Table
            // frm.set_query('item_code', 'items', () => {
            //       return {
            //             filters: {
            //                   item_group: 'Products'
            //             }
            //       }
            // });






            // //20. frm.add_child  
            // let newRecord = frm.add_child('family_members', {
            //       name1: "ramesh koradiya",
            //       relation: "Father"
            // })


            // //21. frm.call()
            // frm.call({
            //       method: "demoapp1.demo_module.doctype.document_api_doc.document_api_doc.say_hello",
            //       args: { name: "Vrutant" },
            //       callback: function (r) {
            //             frappe.msgprint(r.message); // Will show "Hello Vrutant!"
            //       }
            // });


            // //22. frm.trigger
            // frm.trigger("my_custom_event");  //this event is specified at the top 
            // frm.trigger("email") //email event also run which is spcified in below


            // //23. frm.get_selected 
            // let selected = frm.get_selected();
            // console.log(selected);




            // //24.  frm.clear_custom_buttons 
            // frm.add_custom_button("Button 1", () => frappe.msgprint("Button 1 clicked"));
            // frm.add_custom_button("Button 2", () => frappe.msgprint("Button 2 clicked"));

            // // Later, remove all custom buttons
            // frm.clear_custom_buttons();




           


      },
       //25. frm.ignore_doctypes_on_cancel_all
      onload: function(frm) {
            frm.ignore_doctypes_on_cancel_all = ["Payment Entry"];
        },

      name1(frm) {
            //  //4. frm.enable_save / frm.disable_save 
            // if (!frm.doc.name1) {
            //       frm.disable_save();
            // } else {
            //       frm.enable_save();
            // }









      },
      email(frm) {
            if (!frm.doc.email) {
                  frm.set_intro("Email is missing! Please enter an email.", "red");
            } else {
                  frm.set_intro("All good! You can proceed.", "green");
            }
      }
});
