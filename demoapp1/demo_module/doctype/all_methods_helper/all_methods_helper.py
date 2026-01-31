# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AllMethodsHelper(Document):
	def validate(self):
		pass
		#Document Api 

		# 1. frappe.get_doc

		# doc = frappe.get_doc("Document API Doc", "Vrutant136")
		# frappe.msgprint(f"Name: {doc.name1}, Email: {doc.email}")


		# doc = frappe.get_doc({
		# 	"doctype": "Document API Doc",
		# 	"name1": "Alice",
		# 	"phone": "1112223333",
		# 	"email": "alice@example.com",
		# 	"gender": "Female"
		# 	})
		# doc.insert()  # Save the new document


		# user = frappe.get_doc(doctype='Document API Doc', email='deva@example.com')
		# user.insert()

		







		# 2.frappe.get_last_doc
		# a = frappe.get_last_doc("Document API Doc")
		# frappe.msgprint(f"email of last added doc is : {a.email}")


		# task = frappe.get_last_doc('Document API Doc', filters={"name1": "Vrutant"})
		# frappe.msgprint(f"email of last added doc is : {task.email}")



		# task = frappe.get_last_doc('Document API Doc', filters={"name1": "Vrutant"}, order_by="name1 desc")
		# frappe.msgprint(f"email of last added doc is : {task.email}")






		# 3. frappe.get_cached_doc
		# doc = frappe.get_cached_doc("Document API Doc", "Vrutant136")
		# frappe.msgprint(f"Name: {doc.name1}, Email: {doc.email}")







		# 4. frappe.new_doc 
		# doc = frappe.new_doc('Document API Doc')
		# doc.name1 = 'Raj'
		# doc.email = 'raj@gmail.com'
		# doc.insert()





		# 5 . frappe.delete_doc
		# a = frappe.delete_doc("Document API Doc","139")





		# 6. frappe.rename_doc
		# a= frappe.rename_doc('Document API Doc', 'Vrutant136', 'Vrutant494')




		#7. frappe.get_meta
		# meta = frappe.get_meta('Document API Doc')
		# frappe.msgprint(str(meta.get_field("email").fieldtype)) # Get field type
		# frappe.msgprint(" , ".join([field.fieldname for field in meta.fields])) # Access all fieldnames
		# #meta.get_custom_fields() # [field1, field2, ..]





		# @@@@@@@@@@@@  Document Methods  @@@@@@@@@@@

		#1. doc.insert() above done


		#2. doc.save()
		# doc = frappe.new_doc('Document API Doc')
		# doc.name1 = 'MOhan'
		# doc.email = 'mohan@gmail.com'
		# doc.save()




		# 3.doc.delete 
		# x = frappe.get_doc("Document API Doc","MOhan143")
		# x.delete()


		#4.doc.get_doc_before_save
		# old = self.get_doc_before_save()
		# if old and old.name1 != self.name1:
		# 	frappe.msgprint(f"Status changed from {old.name1} to {self.name1}")
		# else:
		# 	frappe.msgprint("Nothing change")	





		#5. doc.has_value_changed

		# # Fetch an existing document
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Change some values
		# doc.name1 = "Vrutant Koradiya"
		# doc.email = "vrutant@gmail.com"
		# # Check if a field value changed
		# if doc.has_value_changed("name1"):
		# 	frappe.msgprint(f"Name has changed to {doc.name1}")
		# if doc.has_value_changed("email"):
		# 	frappe.msgprint(f"Email has changed to {doc.email}")
		# # Save the changes
		# doc.save()



		#6. doc.reload 

		# # Fetch a document
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Another process updates status in the database directly
		# # # Your doc object still has the old value
		# frappe.msgprint(doc.name1)  # Old value
		# # Reload to get the latest database values
		# doc.reload()
		# frappe.msgprint(doc.name1)  # Updated value from DB




		#7. doc.check_permission 
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Check if user can write (update) this document
		# doc.check_permission(permtype="write")  # Raises error if user cannot write
		# # Check if user can read this document
		# doc.check_permission(permtype="read")   # Raises error if user cannot read



		#8. doc.get_title 
		# doc =  frappe.get_doc("Document API Doc", "Vrutant494")
		# title = doc.get_title()
		# frappe.msgprint(f"The task title is: {title}")



		#9. doc.notify_update 
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Some server-side changes done here
		# doc.email = "vrutantpatel@gmail.com"
		# # Notify clients that the doc has been updated
		# doc.notify_update()




		# # 10.doc.db_set
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Update status directly in the database
		# doc.db_set("email", "vrutant999999@gmail.com")
		# frappe.msgprint("email updated")
		# # This changes the field and updates modified timestamp, but skips validate/on_update



		#11. doc.append 
		# doc = frappe.get_doc("Client Script Doc", "--144")
		# # Add a new row to the subtasks table
		# doc.first_name="Nikunj"
		# doc.append("family_members", {
		# 	"name1": "HItesh BHAI",
		# 	"relation": "Father"
		# })
		# # Save the parent document
		# doc.save()



		#12. doc.get_url 
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# url = doc.get_url()
		# frappe.msgprint(url)



		# #13. doc.add_comment 
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Add a comment of type "Comment"
		# doc.add_comment("Comment", "This task needs to be completed by tomorrow.")
		# # # You can also add system-style info
		# doc.add_comment("Info", "Status changed to In Progress")



		# #14. doc.add_seen 
		# doc =  frappe.get_doc("Document API Doc", "Vrutant494")

		# # Mark as seen by current user
		# doc.add_seen()

		# # Mark as seen by a specific user
		# doc.add_seen("test@example.com")
		# frappe.msgprint("done")



		# #15. doc.add_viewed
		# doc =  frappe.get_doc("Document API Doc", "Vrutant494")

		# # Mark as seen by current user
		# doc.add_viewed()

		# # Mark as seen by a specific user
		# doc.add_viewed("test@example.com")
		# frappe.msgprint("done")






		#16 doc.add_tag
		# doc =  frappe.get_doc("Document API Doc", "Vrutant494")
		
		# # Add a tag
		# doc.add_tag("urgent")
		# # Add another tag
		# doc.add_tag("backend")
		# frappe.msgprint("Doen")




		#17. doc.get_tags
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Get all tags of this task
		# tags = doc.get_tags()
		# frappe.msgprint(str(tags))






		# #18. doc.run_method 
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# doc.run_method('validate') # this will run validate method of Document API Doc from here means trigger validate event





		#19. doc.queue_action
		# doc = frappe.get_doc("Document API Doc", "Vrutant494")
		# # Queue the submit action to run in background
		# doc.queue_action("submit") #here it made my record submitted , still my doctype is not Submittable ....



		#20.doc.get_children()
		# doc = frappe.get_doc("tree doctype", "tpt65k6a8i")  # tree doctype -> doctype name ,  tpt65k6a8i -> parent field 
		# # Get children of tpt65k6a8i department
		# for child in doc.get_children():
		# 	frappe.msgprint(child.name)


		# # It can also be applied recursively
		# doc = frappe.get_doc("tree doctype", "tpt65k6a8i")  # tree doctype -> doctype name ,  tpt65k6a8i -> parent field 
		# # Get children of tpt65k6a8i department
		# for child in doc.get_children():
		# 	frappe.msgprint(child.name)
		# 	for grand_child in child.get_children():
		# 		frappe.msgprint(grand_child.name)





		#21. doc.get_parent() 
		# doc = frappe.get_doc("tree doctype", "baueo74ncm") 
		# x= doc.get_parent()
		# frappe.msgprint(x.name)



		#22. doc.db_insert() 
		# doc = frappe.new_doc('Document API Doc')
		# doc.name1 = 'Manjulika'
		# doc.email = 'manjulika@gmail.com'
		# doc.db_insert()
		# frappe.msgprint("added")






		#23. doc.db_update()
		# doc = frappe.new_doc('Document API Doc')
		# doc.name1 = 'Manjulika PAtel'
		# doc.email = 'manjulika@gmail.com'
		# doc.db_update()
		# frappe.msgprint("added")





		





		



			



		 	







		




		

















