// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

 frappe.ui.form.on("Server Scripting Doc", {



      
      //this is a code for frm.call() method..
//    enable: function(frm){
//       frm.call({
//             doc: frm.doc,
//             method: 'say_hello',
//             args:{
//               msg: "hello from client side"
//             },
//             freeze:true,
//             freeze_message:"processing",
            
//             callback: function(r){
//                   frappe.msgprint(r.message)
//             }

//       });
//    }






     //code for frappe.call() 
     enable: function(frm){
      frappe.call({
            method: "demoapp1.demo_module.doctype.client_script_doc.client_script_doc.say_hellow",
            args:{
                  msg:"hello Hello from client script .py file"
            },
            freeze:true,
            freeze_message: "processing",
            callback: function(r){
                  frappe.msgprint(r.message)
            }
      })
     }




 })
