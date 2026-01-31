# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

from this import d
import frappe
from frappe.model.document import Document


#for first video coding is starting from the end ... means basic of server scripting is starting from end .. 1. like event  2. fetching value
class ServerScriptingDoc(Document):
      pass
      # def on_update(self):
      #       frappe.msgprint("this event ca be trigger after on_submit...... ")
      



      # all events
      #after_save is not available
      #after_submit is not available
      #after_cancel is not available
      #befor_delete is not available
      
      # def before_insert(self):
      #       frappe.msgprint(f"Before Insert")

      # def after_insert(self):
      #       frappe.msgprint(f"After Insert")

      # def before_validate(self):
      #       frappe.msgprint(f"Before Validate")

      # def before_save(self):
      #       frappe.msgprint(f" Before Save")


      # def before_submit(self):
      #       frappe.msgprint(f"Before Submit")


      # def before_cancel(self):
      #       frappe.msgprint(f"Before Cancel")

      # def after_delete(self):
      #       frappe.msgprint(f"After Delete")

      # def before_print(self , method):
      #       frappe.msgprint(f"before print event is called")

      # def on_trash(self):
      #       frappe.msgprint("deleted , on trash events")   

      # def on_cancel(self):
      #       frappe.msgprint("on cancel")

      # def on_submit(self):
      #       frappe.msgprint("on submit event")

      # def validate(self):
      #       frappe.msgprint("validate events")

      # def before_save(self):
      #       frappe.msgprint("before save is called")

      # def on_update(self):
      #       frappe.msgprint("on update")


      # def on_update_after_submit(self):
      #       frappe.msgprint("on update after submit")

      
  






















      # #frm_call()
      # @frappe.whitelist()
      # def say_hello(self,msg):
      # 	import time
      # 	time.sleep(5)
      # 	#frappe.msgprint(msg)
      # 	#self.email = 'mayank@gmail.com'
      # 	return "hello how are you i am fine"
















      #get_value()
      # def validate(self):
      # 	fname , lname = frappe.get_value('Client Script Doc','Prit-Gathethariya-45',['first_name','last_name'])
      # 	frappe.msgprint(f"{fname} {lname}")


      # #set_value()
      # def validate(self):
      # 	a = frappe.set_value('Client Script Doc','krish-Darji-28','last_name','Malhotra')

      # 	fname , lname = frappe.get_value('Client Script Doc','krish-Darji-28',['first_name','last_name'])
      # 	frappe.msgprint(f"{fname} {lname}")	

      # #Not allowed to change Last Name after submission from Gathethariya to Gathethariya2.0	





      #exists() - here use .db.
      # def validate(self):
      # 	if frappe.db.exists("Client Script Doc",'krish-Darji-28'):
      # 		frappe.msgprint("yes exists")
      # 	else:
      # 		frappe.msgprint('not exists')	



      #count() - here use .db.
      # def validate(self):
      # 	a = frappe.db.count('Client Script Doc')
      # 	frappe.msgprint(f"total reocrds is {a}")
      
      

      # #sql() - here use .db.
      # def validate(self):
      # 	data = frappe.db.sql("""select first_name from `tabClient Script Doc`""",as_dict=True)
      # 	for i in data:
      # 		frappe.msgprint(f"name is {i.first_name}")

        
      
      
      
      
      
      
      
      
      


      
      
      
      # #get_list() - here we can use db.get_list()

      # #sy:  frappe.get_list(doctype, filters=None, fields=None, limit=None, order_by=None, as_dict=True)

      # def validate(self):
      # 	a = frappe.get_list("Client Script Doc",
      # 	# filters={
      # 	# 	'enable':1
      # 	# },
      # 	 fields=["first_name"],
      # 	 order_by="first_name"

      # 	)
            
      # 	for i in a:
      # 		frappe.msgprint(f"name is : {i.first_name}")















      #Document Methods
      #1.insert() - done
      #2. save() same as insert()

      # #3. delete()
      # def validate(self):
      # 	a = frappe.get_doc('Client Script Doc','rupali-shah-22')
      # 	a.delete()
      # #here Submitted Record cannot be deleted. You must Cancel it first. you can write which is in draft status ... 

      #4. db_set()
      # def validate(self):
      # 	a = frappe.get_doc('Client Script Doc','Prit-Gathethariya-45')
      # 	a.db_set('full_name','Prit Gathethariya')










      # #delete_doc()   sy : frappe.delete_doc('DOCTYPE_name','unique filed name which is set by naming series')
      # def validate(self):
      # 	frappe.delete_doc('Client Script Doc', 'monika-jhat-29')

      # #here Submitted Record cannot be deleted. You must Cancel it first. you can write which is in draft status ... 	
      
      
      
      
      
      
      
      
      
      
      
      
      
      # #new_doc() with insert() , append()
      # def validate(self):
      # 	doc = frappe.new_doc('Client Script Doc')
      # 	doc.first_name = 'Prit'
      # 	doc.last_name = 'Gathethariya'
      # 	doc.email = 'prit@gmail.com' 

      # 	doc.append('family_members',{
      # 		'name1':'ashokbhai',
      # 		'relation':'father'
      # 	})
            
      # 	member_data = [
      # 		{'name1': 'manisha', 'relation': 'mother'},
      #            {'name1': 'jay', 'relation': 'brother'},
      #            {'name1': 'janki', 'relation': 'step sister'}
      #       ]
      # 	for i in member_data:
      # 		doc.append('family_members',i)

      # 	doc.insert()














      # fetch value from doctype using get_doc()

      # 1 taking value using normal way
      # def validate(self):
      # 	doc = frappe.get_doc('Server Scripting Doc','vrutant-koradiya-33') #here use unique name(which is my naming sereis) which is automatically generated while creating record not an field_name of record
      # 	frappe.msgprint(f"name is {doc.first_name}")


      # #2fetch another Doc data

      # def validate(self):
      # 	data = frappe.get_doc("Client Script Doc",self.client_sidee_script) 
      # 	frappe.msgprint(f"name is {data.first_name} & {data.last_name}")

      # #here we first add a link for client side Doc in server Doc and access Client Script Doc here and also its have one file_name(client_sidee_script) because it is added in Server Scripting Doc & our working file is server scripting .... 
      
      #       #now access client Doc's child table data , which is inside the client side Doc field 'family_members'

      # 	for row in data.get("family_members"):
      # 		frappe.msgprint(f"{row.idx} member name is {row.name1} & relation is {row.relation}")

      
      
      
      
      
      
      
      
      
      
      
      # #fetch single value
      # def validate(self):
      # 	frappe.msgprint(f"your first name is {self.first_name}")

      

      # #fetch child table data
      # def validate(self):
      # 	for row in self.get('family_members'): #here you need to write main doc field_name(family_members) where type is table , option is child Doc name, you can check on doctype server scripting Doc where one field is Table field
      #             frappe.msgprint(f"{row.idx} name is {row.name1} & relation is {row.relation}")















