# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class DatabaseAPI(Document):
	def validate(self):
		pass
		


		#1️⃣6️⃣ frappe.db.describe

		# table_info = frappe.db.describe("Database API")
		# print("#"*50)
		# print("\n"*10)
		# print(table_info)
		# print("\n"*10)
		# print("#"*50)

		








		#1️⃣3️⃣ frappe.db.sql

		# #2. SELECT with filter values (safe query)
		# values = {'min_num': 20, 'max_num': 80}
		# records_with_filter = frappe.db.sql(""" SELECT name1, number FROM `tabDatabase API` WHERE number BETWEEN %(min_num)s AND %(max_num)s """,
		# 	values=values, as_dict=True)
			
		# print("#"*50)
		# print("\n"*10)
		# print(records_with_filter)
		# print("\n"*10)
		# print("#"*50)



		# # #1. Simple SELECT query
		# records = frappe.db.sql(""" SELECT name1, number FROM `tabDatabase API` WHERE `check` = 1 """, as_dict=True)
		
		# print("#"*50)
		# print("\n"*10)
		# print(records)
		# print("\n"*10)
		# print("#"*50)




		#1️⃣2️⃣ frappe.db.rollback



		# #2. Rollback to a savepoint
		# frappe.db.savepoint("before_update")
		
		# # risky update
		# frappe.db.set_value('Database API', 'DBAPI-0001', 'number', 555)
		
		# # if needed, rollback only till savepoint
		# frappe.db.rollback(save_point="before_update")
		
		# print("#"*50)
		# print("\n"*10)
		# print("Rolled back to savepoint 'before_update' — later changes undone only.")
		# print("\n"*10)
		# print("#"*50)





		# #1. Rollback full transaction
		# # Example: update something and then rollback it
		# frappe.db.set_value('Database API', '32', 'number', 999)
		
		# # something goes wrong
		# frappe.db.rollback()
		
		# print("#"*50)
		# print("\n"*10)
		# print("Transaction rolled back completely — changes undone.")
		# print("\n"*10)
		# print("#"*50)

		



		#1️⃣1️⃣ frappe.db.savepoint


		# #1. create a savepoint before risky operation
		# frappe.db.savepoint("before_update")
		
		# # perform some operations
		# frappe.db.set_value('Database API', '31', 'number', 69)
		
		# # if everything is fine, continue normally
		# # # if error occurs later, we can rollback to this savepoint  rollback('before_update')
		 
		# print("#"*50)
		# print("\n"*10)
		# print("Savepoint 'before_update' created successfully.")
		# print("\n"*10)
		# print("#"*50)








		
		
		#🔟 frappe.db.commit 
		
		#1. Update a record manually, then commit
		frappe.db.set_value('Database API', '31', 'number', 800)
		frappe.db.commit()
		
		print("#"*50)
		print("\n"*10)
		print("Database changes committed successfully.")
		print("\n"*10)
		print("#"*50)


		



		# #9️⃣ frappe.db.truncate

		# #2. Truncate an internal table

		# #1. Truncate your custom Doctype table
		# frappe.db.truncate('Database API')
		# print("#"*50)
		# print("\n"*10)
		# print("All records from Database API permanently removed (table truncated).")
		# print("\n"*10)
		# print("#"*50)









		# #8️⃣ frappe.db.delete
		
		# #4. Truncate an internal table

		# #3. ⚠️ Delete all records from Doctype (use carefully!)
		# frappe.db.delete('Database API')
		# print("#"*50)
		# print("\n"*10)
		# print("All records from Database API deleted!")
		# print("\n"*10)
		# print("#"*50)



		# #2. Delete all records where check = 0
		# frappe.db.delete('Database API', {'check': 0})
		# print("#"*50)
		# print("\n"*10)
		# print("All records with check = 0 deleted.")
		# print("\n"*10)
		# print("#"*50)



		# #1. Delete specific records where number ≤ 50
		# frappe.db.delete('Database API', {'number': ('<=', 50)})
		# print("#"*50)
		# print("\n"*10)
		# print("Records with number ≤ 50 deleted successfully.")
		# print("\n"*10)
		# print("#"*50)

		







		# #7️⃣ frappe.db.count

		# #1. Count all records
		# total_records = frappe.db.count('Database API')
		# print("#"*50)
		# print("\n"*10)
		# print(total_records)
		# print("\n"*10)
		# print("#"*50)

		# #2. Count records with filter
		# total_checked = frappe.db.count('Database API', {'check': 1})
		# print("#"*50)
		# print("\n"*10)
		# print(total_checked)
		# print("\n"*10)
		# print("#"*50)












		
		# #6️⃣ frappe.db.exists
		# #Note : here it does not print True & Flase , to get True & False use bool() , inside it write you command , watch ex.3

		
		# #3. Check using a dict including doctype
		# check_dict = bool(frappe.db.exists({'doctype': 'Database API', 'name1': 'anupamaaaaa'}))
		# print("#"*50)
		# print("\n"*10)
		# print(check_dict)
		# print("\n"*10)
		# print("#"*50)



		# #2. Check by doctype + filters
		# check_filters = frappe.db.exists('Database API', {'name1': 'Rajkumar', 'check': 1})
		# print("#"*50)
		# print("\n"*10)
		# print(check_filters)
		# print("\n"*10)
		# print("#"*50)


		# #1. Check by name
		# check_name = frappe.db.exists('Database API', '2')
		# print("#"*50)
		# print("\n"*10)
		# print(check_name)
		# print("\n"*10)
		# print("#"*50)




		# # 5️⃣ frappe.db.set_value

		# #3. Update without modifying the modified timestamp
		# update_no_modified = frappe.db.set_value('Database API', '3', 'number', 4343, update_modified=False)
		# print("#"*50)
		# print("\n"*10)
		# print(update_no_modified)
		# print("\n"*10)
		# print("#"*50)
		


		# #2. Update multiple fields
		# update_fields = frappe.db.set_value('Database API', '2', {
		# 	'name1': 'Updated Name2',
		# 	'number': 992466,
		# 	 'check': 1
		# 	 })
		# print("#"*50)
		# print("\n"*10)
		# print(update_fields)
		# print("\n"*10)
		# print("#"*50)


		# #1. Update a single field
		# update_subject = frappe.db.set_value('Database API', '1', 'name1', 'Updated Name1')
		# print("#"*50)
		# print("\n"*10)
		# print(update_subject)
		# print("\n"*10)
		# print("#"*50)












		
		# #4️⃣ frappe.db.get_single_value

		# #2. custom example
		# dbapi_number = frappe.db.get_single_value('isSingle Doctype','version')
		# print("#"*50)
		# print("\n"*10)
		# print(dbapi_number)
		# print("\n"*10)
		# print("#"*50)


		# #1. Example with your setup
		# timezone_value = frappe.db.get_single_value('System Settings', 'backup_limit')
		# print("#"*50)
		# print("\n"*10)
		# print(timezone_value)
		# print("\n"*10)
		# print("#"*50)











		# #3️⃣ frappe.db.get_value

		# #4. Get value using filters
		# filtered_values = frappe.db.get_value('Database API', {'check': 1}, ['name1', 'number'])
		# print("#"*50)
		# print("\n"*10)
		# print(filtered_values)
		# print("\n"*10)
		# print("#"*50)
		# #note :  When using filters, it returns the first matching record only.



		# #3. Get multiple values as dictionary
		# dict_values = frappe.db.get_value('Database API', '2', ['name1', 'check', 'number'], as_dict=1)
		# print("#"*50)
		# print("\n"*10)
		# print(dict_values)
		
		
		# # Access individual values
		# print(dict_values.name1)
		# print(dict_values.check)
		# print(dict_values.number)

		# print("\n"*10)
		# print("#"*50)
		# #note: if you dont write fieldname in method or then you try to access it will show None



		# #2. Get multiple field values
		# multi_values = frappe.db.get_value('Database API', '2', ['name1', 'number'])
		# print("#"*50)
		# print("\n"*10)
		# print(multi_values)
		# print("\n"*10)
		# print("#"*50)


		# #1. Get single field value
		# single_value = frappe.db.get_value('Database API', '2', 'name1')
		# print("#"*50)
		# print("\n"*10)
		# print(single_value)
		# print("\n"*10)
		# print("#"*50)











		# #2️⃣ frappe.db.get_all

		# #4. Count records grouped by check
		# records = frappe.db.get_all('Database API',fields=['count(name) as count', 'check'], group_by='`check`')
		# print("#"*50)
		# print("\n"*10)
		# print(records)
		# print("\n"*10)
		# print("#"*50)




		# #3. Filter records and get specific fields
		# records = frappe.db.get_all('Database API',filters={'check': 1},fields=['name1', 'number'], order_by='number desc')
		# print("#"*50)
		# print("\n"*10)
		# print(records)
		# print("\n"*10)
		# print("#"*50)





		# #2. Get all values of a single field using pluck
		# names = frappe.db.get_all('Database API', pluck='name1')
		# print("#"*50)
		# print("\n"*10)
		# print(names)
		# print("\n"*10)
		# print("#"*50)
		






		# #1. Get all record names (ignore permissions)
		# print("#"*50)
		# print("\n"*10)
		# records = frappe.db.get_all('Database API')
		# print(f" records are: {records}")
		# print("\n"*10)
		# print("#"*50)
		








		# #1️⃣frappe.db.get_list()
		

		# #5 . Count records grouped by check field
		# print("#"*50)
		# print("\n"*10)
		# records = frappe.db.get_list('Database API',
		# fields=['count(name) as count', 'check'],
		# group_by='`check`')
		# print(records)
		# print("\n"*10)
		# print("#"*50)
		# #note : please use backticks `` on group_by





		# #4. Conditional / Range filters
		# # Number greater than 5
		# a = frappe.db.get_list('Database API', filters=[['number', '>', 100]] , fields=['name1', 'number'])
		# print("#"*50)
		# print("\n"*10)
		# print(a)
		
		# # Number between 3 and 10 - this is not working
		# b = frappe.db.get_list('Database API', filters=[['number', 'between', [0,500]]] , fields=['name1', 'number']    )
		# print(b)
		
		# # Name1 contains "test"
		# c = frappe.db.get_list('Database API', filters={'name1': ['like', '%test%']} , fields=['name1', 'number'])
		# print(c)
		# print("\n"*10)
		# print("#"*50)




		 
		# #3. Filter records
		# records = frappe.db.get_list('Database API',
		# filters={'check': 1},
		# fields=['name1','number'],
		# order_by='name1 desc',
		# start=0,
		# page_length=3,
		# as_list=True
		# )
		# print("#"*50)
		# print("\n"*10)
		# print(f"rocord by filter : {records}")
		# print("\n"*10)
		# print("#"*50)
		


		
		# #2. Get all values of a single field using pluck
		# names = frappe.db.get_list('Database API', pluck='name1')
		# print("#"*50)
		# print("\n"*10)
		# print(names)
		# print("\n"*10)
		# print("#"*50)
		


		# #1. Get all record names (default)
		# records = frappe.db.get_list('Database API')
		# print("#"*50)
		# print("\n"*10)
		# print(f"records are : {records}")
		# print("\n"*10)
		# print("#"*50)
		

