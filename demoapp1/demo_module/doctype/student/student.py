# Copyright (c) 2025, vrutant and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document



class Student(Document):
	
	def validate(self):
		total_main_marks = 200
		total_marks = 0
		for x in self.student_marks:
			total_marks = x.marks + total_marks
		frappe.msgprint(f"total marks is : {total_marks}")




		if total_marks > total_main_marks:
			frappe.throw("Marks must be under 0-100 for each subject")
		
			
			
		
		py_marks = 0
		js_marks = 0
		for x in self.student_marks:
			if x.subject_name == "Python":
				py_marks = x.marks
			elif x.subject_name == "JavaScript":
				js_marks = 	x.marks

		frappe.msgprint(f"python mark is : {py_marks} & javascript mark is : {js_marks}")	

		percentage = (py_marks + js_marks) / total_main_marks * 100
		frappe.msgprint(f"percentage is {percentage}")

		self.custom_percentage = percentage

		#grade
		if self.custom_percentage >= 90:
			self.grade = 'A'
		elif 	self.custom_percentage >= 80:
			self.grade = 'B'
		elif 	self.custom_percentage >= 70:
			self.grade = 'C'
		elif 	self.custom_percentage >= 60:
			self.grade = 'D'
		else:
			self.grade = 'F'

				


	
			
			

 
				

	
	
	
	
		





