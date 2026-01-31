

import frappe

#Create
@frappe.whitelist(allow_guest=True)
def create_record(**data):
    try:
        doc = frappe.get_doc({
            "doctype": "REST API",
            "name1": data.get("name1"),
            "age": data.get("age"),
            "email": data.get("email"),
            "location": data.get("location")
        })
        doc.insert()
        frappe.db.commit()
        return {"message": "Record created successfully"}
    except Exception as e:
        return {"error": str(e)}

#get only one
@frappe.whitelist(allow_guest=True)
def get_single(name):
    try:
        doc = frappe.get_doc("REST API", name)
        return {"Record fetched successfully"}, doc
        
    except frappe.DoesNotExistError:
        return {"error": f"Record with name {name} not found"}
    except Exception as e:
        return {"error": str(e)}

#get all records
@frappe.whitelist(allow_guest=True)
def getalldata():
    method = frappe.request.method
    try:
        doc = frappe.db.get_all("REST API")
        return doc , {f"method is {method}"}
    except frappe.DoesNotExistError:
        return {"error": f"Records  not found"}
    except Exception as e:
        return {"error": str(e)}

#Update 
@frappe.whitelist(allow_guest=True)
def update_rcord(recordname, location=None, age=None, email=None, name1=None):
    try:
        doc = frappe.get_doc("REST API", recordname)

       
        if location: doc.location = location
        if age: doc.age = age
        if email: doc.email = email
        if name1: doc.name1 = name1

        doc.save()
        frappe.db.commit()
        return {"message": "Record updated successfully"},doc

    except frappe.DoesNotExistError:
        return {"error": f"Record with name {recordname} not found"}
    except Exception as e:
        return {"error": str(e)}


#  Delete 
@frappe.whitelist(allow_guest=True)
def delete_record(name):
    method = frappe.request.method
    try:
        frappe.delete_doc("REST API", name)
        frappe.db.commit()
        return {"message": "Record deleted successfully"} , {f"method is {method}"}
    except frappe.DoesNotExistError:
        return {"error": f"Record with name {name} not found"}
    except Exception as e:
        return {"error": str(e)}




# demoapp1.demo_module.Rest API.rest_api.