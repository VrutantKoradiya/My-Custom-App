


import frappe

@frappe.whitelist(allow_guest=True)
def addStudentRecord(**data):
      try:
            doc = frappe.get_doc({
            "doctype":"Student",
            "student_id": data.get("student_id"),
            "name1":data.get("name1"),
            "gender": data.get("gender"),
            "date_of_birth": data.get("date_of_birth"),
            "enrollment_date":data.get("enrollment_date"),
            "student_marks":data.get("student_marks"),
            "notes":data.get("notes"),
            "status":data.get("status")
            })
            doc.insert()
            frappe.db.commit()
            return "Record create successfully" , doc

      except Exception as e:
            return {"error": str(e)}   





      