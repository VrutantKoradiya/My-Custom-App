import frappe
#from frappe.core.doctype.communication.email import make    

# #send an email by using doc_events.
# def sendEmail(doc,method):
#     a = frappe.sendmail(
#         recipients=["starramesh19@gmail.com"],
#         subject=f"New Student Created: {doc.name1}",
#         message=f"""
#             Hello Ramesh,<br><br>
#             A new student record has been created.<br><br>
#             <b>Name:</b> {doc.name1}<br>
           
#             Regards,<br>
#             Frappe System
#         """,
#         attachments=[frappe.attach_print(doc.doctype, doc.name, file_name=doc.name)],   # generate pdf dynamically
#         reference_doctype="Student",
#         reference_name=doc.name
#     )
#     if a:
#         frappe.msgprint("Email sent successfully")
#     else:
#         frappe.msgprint("Email sending failed")
    





# #send an email by background job.   here we use same function for background job and doc_events.
# @frappe.whitelist()
# def send_student_email(doc, method):
#     frappe.enqueue(sendEmail,   # demoapp1.email.sendEmail
#         queue='short',    
#     )
# #background job doesnt print anything ..... on the screen 





# #send mail from cleint side by using frappe.call()
# @frappe.whitelist()
# def sendEmailfromclient(student_name):

#     doc = frappe.get_doc("Student", student_name)

#     x = frappe.sendmail(
#         recipients=["starramesh19@gmail.com"],
#         subject=f"New Student Created: {doc.name1}",
#         message=f"""
#             Hello Ramesh,<br><br>
#             A new student record has been created.<br><br>
#             <b>Name:</b> {doc.name1}<br>
           
#             Regards,<br>
#             Frappe System
#         """,
#         attachments=[frappe.attach_print(doc.doctype, doc.name, file_name=doc.name)],   # generate pdf dynamically
#         reference_doctype="Student",
#         reference_name=doc.name
#     )





#  # #using an template 
# @frappe.whitelist()
# def sendmailusingtemplate(student_name):
#     student = frappe.get_doc("Student", student_name)
#     template = frappe.get_doc("Email Template","Student Demo")

#     subject = frappe.render_template(template.subject, {"doc": student})
#     message = frappe.render_template(template.response, {"doc": student})

#     frappe.sendmail(
#         recipients=["starramesh19@gmail.com"],
#         subject=subject,
#         message=message,
#         reference_doctype="Student",
#         reference_name=student.name
#     )






# # #immidiate sending an mail 
# from frappe.email.queue import flush

# @frappe.whitelist()
# def senddirectemail(student_name):
#     doc = frappe.get_doc("Student", student_name)
#     # Step 1: Queue the mail
#     frappe.sendmail(
        
#         recipients=["starramesh19@gmail.com"],
#         subject="Immidiate Email",
#         message="hello ramesh how are you this is an immidaite email i sending ..... ",
#         reference_doctype="Student",
#         reference_name=doc.name
#     )

#     # Step 2: Flush immediately (force send)
#     flush()

#     return "Email sent to starramesh19@gmail.com"







# # send from background 
# def send_custom_email(recipient,subject,message,reference_doctype,reference_name):
     
#    frappe.sendmail(
#         recipients=recipient,
#         subject=subject,
#         message=message,
#         reference_doctype=reference_doctype,
#         reference_name=reference_name

#       )
# @frappe.whitelist()
# def makeenqueue(student_name):
#     doc = frappe.get_doc('Student',student_name)

#     frappe.enqueue(send_custom_email,
#     queue="short",
#     recipient="starramesh19@gmail.com",
#     subject="Custom Background Email",
#     message="Hello! This email is sent with arguments from an background.",
#     reference_doctype="Student",
#     reference_name=doc.name
#     )
    



    



