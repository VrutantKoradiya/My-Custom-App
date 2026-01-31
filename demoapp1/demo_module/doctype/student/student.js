// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.ui.form.on("Student", {



    // refresh: function(frm) {
    //     // Add a custom button
    //     frm.add_custom_button("Send Email from background...", function() {
    //         frappe.call({
    //             method: "demoapp1.email.makeenqueue",
    //             args: {
    //                 student_name: frm.doc.name
    //             },
    //             callback: function(r) {
    //                 frappe.msgprint("Email sent successfully!");
    //             }
    //         });
    //     });
    // },

    




    //send mail immidate
    // refresh: function(frm) {
    //     // Add a custom button
    //     frm.add_custom_button("Send Email immidate...", function() {
    //         frappe.call({
    //             method: "demoapp1.email.senddirectemail",
    //             args: {
    //                 student_name: frm.doc.name
    //             },
    //             callback: function(r) {
    //                 frappe.msgprint("Email sent successfully!");
    //             }
    //         });
    //     });
    // },
 





    // //using an template
    // refresh: function(frm) {
    //     // Add a custom button
    //     frm.add_custom_button("Send Email...", function() {
    //         frappe.call({
    //             method: "demoapp1.email.sendmailusingtemplate",
    //             args: {
    //                 student_name: frm.doc.name
    //             },
    //             callback: function(r) {
    //                 frappe.msgprint("Email sent successfully!");
    //             }
    //         });
    //     });
    // },



    // //send email from button/client side
    // refresh: function(frm) {
    //     // Add a custom button
    //     frm.add_custom_button("Send Email to Ramesh", function() {
    //         frappe.call({
    //             method: "demoapp1.email.sendEmailfromclient",
    //             args: {
    //                 student_name: frm.doc.name
    //             },
    //             callback: function(r) {
    //                 frappe.msgprint("Email sent successfully!");
    //             }
    //         });
    //     });
    // },



    // //send email from background job 
    // after_save: function(frm){
    //     frappe.call("demoapp1.email.send_student_email",{
    //         doc: frm.doc,
    //         method: "send_student_email",
    //         callback: function(r){
    //             frappe.msgprint("email send successfully")
    //         }
    //     })

    // },

	validate: function(frm) {
            frm.doc.student_marks.forEach(row => {
                if (row.marks < 0) {
                    frappe.throw("marks must be 0-100");
                }
                else if(row.marks > 100 ){
                    frappe.throw("marks must be 0-100");
                }
            });




        //here add one functionality like we have only two subject if user add 3 then it will throw error
        var total_subject = 0 
        frm.doc.student_marks.forEach(i => {
             total_subject ++
        });
        if(total_subject > 2){
            frappe.throw("We Have only two suvject 'Python' & 'JavaScript'....")
        }
        
    },

    //set subject name on page setup
    setup: function(frm){
       if(frm.is_new()){
        let Python = frm.add_child('student_marks',{
            subject_name:"Python"
           });
           let JavaScript = frm.add_child('student_marks',{
            subject_name:"JavaScript"
       });
       } 
      
   }
});





frappe.ui.form.on("Child Student Marks",{
    //   marks: function(frm, cdt, cdn) {
    //         let row = locals[cdt][cdn];
    //         if (row.marks < 0) {
    //             frappe.throw("Negative marks are not allowed");
    //         }
    //     }
      //this is only for checking marks is negative or not while entering marks
      //so work on parent Doc(class) for validate method .... 
})
