from click import pass_obj
import frappe
from erpnext.stock.doctype.item.item import Item
from frappe.model.document import Document
import json



# by override_doctype_class
# class VRUTANTItem(Item): #here i can also write class VRUTANTItem(Document)
#       def validate(self):
#             frappe.msgprint(f"Hello from Override method in ITEM doctype using override_doctype_class")




# # #by doc_events
# def ChangingITEMcode(doc , method):           #this doc and methoda both are required
#       # doc is the document object (Item)
#       # method is the event name, e.g., "validate"
#       frappe.msgprint(f"Hello from Override method in ITEM doctype using doc_event")



import demoapp1.demo_module.doctype.client_script_doc.client_script_doc as CoreFunction

#override_whitelisted_methods
@frappe.whitelist()
def CustomWHITELISTexample(msg):
      a = CoreFunction.say_hellow(msg)
      frappe.msgprint("hello from Override method in sever script doc doctype using override_whitelisted_methods ")
      
      
      


#week 5 Student Task
def validateStatus(doc,method):
      per = doc.custom_percentage

      if per < 33:
            doc.custom_status = "Fail"
      elif 33 > per < 50:
            doc.custom_status = "Pass"
      elif per > 50:
            doc.custom_status = "Excellent"
      else:
            frappe.msgprint("Percentage cant get")      
  



#week 5 Cusomer Task
def CustomerGroupCount(doc,method):

      # Get previous doc before save
      previous = doc.get_doc_before_save()

      if not previous or previous.customer_group != doc.customer_group:

      # here not previous → This is True if the document is new (no previous version exists).
     
      #previous.customer_group != doc.customer_group → Checks if the Customer Group has changed.

            if doc.customer_group: # check group value is enter not 
                  # Count customers in the same group
                  count = frappe.db.count("Customer", {"customer_group": doc.customer_group})
                  #Update the custom field
                  doc.custom_customer_group_count = count + 1  


#week 6 Student Task
def recalculatedPercentage(doc,method):
      total_main_marks = 200
      total_marks = 0
      for x in doc.student_marks:
            total_marks = x.marks + total_marks
      frappe.msgprint(f"total marks is : {total_marks}")

      if total_marks > total_main_marks:
            frappe.throw("Marks must be under 0-100 for each subject")


      py_marks = 0
      js_marks = 0
      for x in doc.student_marks:
            if x.subject_name == "Python":
                  py_marks = x.marks
            elif x.subject_name == "JavaScript":
                   js_marks = x.marks
      frappe.msgprint(f"python mark is : {py_marks} & javascript mark is : {js_marks}")  

      percentage = (py_marks + js_marks) / total_main_marks * 100
      frappe.msgprint(f"percentage is {percentage}")

      doc.custom_percentage = percentage
      frappe.msgprint("overriden Before save ") 


#frappe.db.commit() - explicitly commits the current database transaction. 
#  means it saves all the changes made within the current transaction to the database & making them permanent.

# week 6 student task for update inactive student as a fail...
def update_status_of_inactive_students():
    
    students = frappe.get_all("Student", filters={"status_in_school": "Inactive"}, fields=["name"])
    
    for i in students:
        doc = frappe.get_doc("Student", i.name)
        doc.custom_status = "Failed" #update status fail of inactive students
        doc.save(ignore_permissions=True)

    frappe.db.commit()  



#week 6 Customer task to count customer group when delete...
def update_group_count_on_delete(doc, method):
      if doc.customer_group:
             count = frappe.db.count("Customer", {"customer_group": doc.customer_group}) - 1
             
      if count < 0:
            count = 0
            
      frappe.db.set_value(doc, {"customer_group": doc.customer_group}, "custom_customer_group_count", count)
      





#week 6 alpha numeric code

def unique_alphanumeric_code(doc, method):
    if doc.custom_alphanumeric_code:
        # check is any other customer already has this code
        exist = frappe.db.exists("Customer", {
            "custom_alphanumeric_code": doc.custom_alphanumeric_code,
            "name": ["!=", doc.name]  # ignore the current document in the search.
      
        })
        
        if exist:
            frappe.throw(f"Customer with code  already exists.")

    


#week 7 task 4 
# Create a new app and write a script that automatically sets a custom 
# field called discount_percentage to 5% before saving any Sales Order.(doctype - Sales Order)
def setDiscountPercentage(doc,method):
      doc.custom_discount_percentage = 5
      frappe.msgprint(f" discount percentage is { doc.custom_discount_percentage} ")




#WEEK 7 TASK 5
#  Create a custom class that extends the core Purchase Order class.
# Add a custom validation to check if a custom field called expected_delivery_date is set. If not, raise an error
#Purchase Order

from erpnext.buying.doctype.purchase_order.purchase_order import PurchaseOrder
class NewPurchaseOrder(PurchaseOrder):
      
      def validate(self):
            if not self.custom_expected_delivery :
                  frappe.throw("Please Enter Expected Delivery Date ..... ")








            
      



      





      
      