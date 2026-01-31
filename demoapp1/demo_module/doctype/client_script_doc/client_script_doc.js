// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.ui.form.on("Client Script Doc", {
      
      //sound hook
      validate(frm){
           
            frappe.utils.play_sound("fire");

            console.log(frm.doc.first_name)           

      },

      

      refresh(frm) {

            //basic client side code     
            //       var a = 10;
            //       var b = 20;
            //       var c = a + b ;
            //    frappe.msgprint(`hello from Vrutant , Total sum is  ${c}`)




            // frappe.prompt([
            //       {
            //           fieldname: 'name_input',
            //           fieldtype: 'Data',
            //           label: 'Enter your name',
            //           reqd: 1
            //       }
            //   ],
            //   function(data) {
            //       let x = data.name_input;
            //       console.log(x);  // You can use x here
            //   }
            // );
      },



      //CLIENT SCRIPT EVENTS
      // // Triggered once when the form is created for the first time
      // setup(frm) {
      //       console.log("Hello from setup");
      // },

      // // Triggered before the form is about to load
      // before_load(frm) {
      //       console.log("Hello from before_load");
      // },

      // // Triggered when the form is loaded and is about to render
      // onload(frm) {
      //       console.log("Hello from onload");
      // },

      // // Triggered after the form is loaded and rendered
      // onload_post_render(frm) {
      //       console.log("Hello from onload_post_render");
      // },

      // // Triggered when the form is fully loaded and displayed
      // refresh(frm) {
      //       console.log("Hello from refresh");
      // },

      // // Field value change (example: called whenever a field value changes)
      // enable(frm) {
      //       console.log("Hello from enable value changed");
      // },

      // //  Table row opened as a form
      // family_members_on_form_rendered(frm) {
      //       console.log("Hello from my_table_field_on_form_rendered");
      // },

      // //Triggered before save is called
      // before_save(frm) {
      //       console.log("Hello from before_save");
      // },

      // // Triggered before validate (validate is called before save internally)
      // validate(frm) {
      //       console.log("Hello from validate");
      // },

      // //Triggered after the form is saved
      // after_save(frm) {
      //       console.log("Hello from after_save");
      // },

      // // Triggered before submit is called
      // before_submit(frm) {
      //       console.log("Hello from before_submit");
      // },

      // // Triggered after submit is done
      // on_submit(frm) {
      //       console.log("Hello from on_submit");
      // },

      // //Triggered before cancel is called
      // before_cancel(frm) {
      //       console.log("Hello from before_cancel");
      // },

      // // Triggered after cancel
      // after_cancel(frm) {
      //       console.log("Hello from after_cancel");
      // },

      // // Triggered before discard
      // before_discard(frm) {
      //       console.log("Hello from before_discard");
      // },

      // // Triggered after discard
      // after_discard(frm) {
      //       console.log("Hello from after_discard");
      // },

      // // 1️⃣7️⃣ Triggered after the timeline is rendered
      // timeline_refresh(frm) {
      //       console.log("Hello from timeline_refresh");
      // },

      // // 📧 Email dialog related
      // get_email_recipient_filters(frm, field) {
      //       frappe.msgprint(`Hello from get_email_recipient_filters for ${field}`);
      //       return {}; // Example: return filters
      // },

      // get_email_recipients(frm, field) {
      //       frappe.msgprint(`Hello from get_email_recipients for ${field}`);
      //       return []; // Example: return list of emails
      // },




     
      
      
     
     
     


    







      //value fetching : frm.doc.field_name
      // after_save:function(frm){
      //       frappe.msgprint(`full name is ${frm.doc.first_name +' '+frm.doc.last_name}`)
      // // }

      // after_save:function(frm){

      //       for(let row of frm.doc.family_members){
      //             frappe.msgprint(`${row.idx}. the family member name is  '${row.name1}' and ralation is '${row.relation}'` )
      //       }
      // },







      //set_intro
      // refresh:function(frm){
      //      frm.set_intro("now you can add you data ...... ")
      // },
      // after_save : function(frm){
      //       frm.set_intro("now please verify if changes require then cancel it .... ")
      // }





      // //is_new()
      // refresh : function(frm){
      //       if(frm.is_new()){
      //             frm.set_intro("this is new form ...... ")
      //       }
      // }




      // //set_value()
      // validate:function(frm){
      //       x = frm.doc.first_name +' '+frm.doc.last_name
      //       frm.set_value('full_name',x)
      // }





      // //add_child
      // validate : function(frm){
      //       let newRecord = frm.add_child('family_members',{
      //             name1:"ramesh koradiya",
      //             relation:"Father"
      //       })
      // }







      // set_df_property()
      // enable: function(frm){
      //       frm.set_df_property('first_name','reqd',1)
      //       frm.set_df_property('last_name','reqd',1)
      // },





      // //toogle_reqd()
      // enable:function(frm){  
      //    frm.toggle_reqd('email',true)
      //  }






      //add_custom_button()
      // refresh: function (frm) {
      //       frm.add_custom_button('Single', () => {
      //             frappe.msgprint("you click me ")
      //       })

      //       frm.add_custom_button('merge1', () => {
      //             frappe.msgprint("you click me 1")
      //       }, 'custom_buttons')

      //       frm.add_custom_button('merge2', () => {
      //             frappe.msgprint("you click me 2")
      //       }, 'custom_buttons')
      // }

});







frappe.ui.form.on('Family member', {
//       //you can also write this code on Family member doctype .js file but you need some steps from ui so i suggest
//       // write here ....



//       //events
//       //    name1: function(frm){
//       //       frappe.msgprint("you add some value in family name")
//       //    },




//       //events
//       //    relation(frm,cdt,cdn){
//       //       frappe.msgprint("you add some value in family relation")
//       //   },  
//       //
//       //  cdt - child doctype  , cdn - child docname

//       //    // THIS IS WRONG AND WILL NOT WORK
//       //    age(frm, 'Family Members', 'some_row_name') {
//       //       // This is not how you define a function in JavaScript.
//       //     },




 //child table event :
        // Triggered before a row is removed from a Table field
      before_family_members_remove(frm,cdt,cdn) {
            frappe.msgprint("Hello from before_childtablefield_remove");
      },

      //Triggered when a row is added to a Table field
      family_members_add(frm,cdt,cdn) {
            const row = locals[cdt][cdn];
            console.log("family_members_add", row, cdt, cdn);
            frappe.msgprint("Hello from childtablefield_add");
      },

      // Triggered after a row is removed from a Table field
      family_members_remove(frm,cdt,cdn) {
            frappe.msgprint("Hello from childtablefield_remove");
      },

      // Triggered when a row is moved/reordered in a Table field
      family_members_move(frm,cdt,cdn) {
            frappe.msgprint("Hello from childtablefield_move");
      },

      // Triggered when a row is opened as a form in a Table field
      family_members_form_render(frm,cdt,cdn) {
            frappe.msgprint("Hello from childtablefield_form_render");
      },


});

