import frappe
from frappe.utils import flt

def execute(filters=None):
    if filters is None:
        filters = {}

    # Define report columns
    columns = [
        {"label": "Student ID", "fieldname": "student_id", "fieldtype": "Int", "width": 100},
        {"label": "Name", "fieldname": "name1", "fieldtype": "Data", "width": 150},
        {"label": "Gender", "fieldname": "gender", "fieldtype": "Select", "width": 100},
        {"label": "Date of Birth", "fieldname": "date_of_birth", "fieldtype": "Date", "width": 120},
        {"label": "Status", "fieldname": "status", "fieldtype": "Select", "width": 100},
        {"label": "Notes", "fieldname": "notes", "fieldtype": "Data", "width": 200},
        {"label": "Percentage", "fieldname": "custom_percentage", "fieldtype": "Percent", "width": 120},
        {"label": "Custom Status", "fieldname": "custom_status", "fieldtype": "Select", "width": 120},
        {"label": "Grade", "fieldname": "grade", "fieldtype": "Data", "width": 100},
    ]

    # Build conditions dynamically
    conditions = []
    values = {}

    if filters.get("student_id"):
        conditions.append("s.student_id = %(student_id)s")
        values["student_id"] = filters.get("student_id")

    if filters.get("name1"):
        conditions.append("s.name1 LIKE %(name1)s")
        values["name1"] = f"%{filters.get('name1')}%"

    if filters.get("gender"):
        conditions.append("s.gender = %(gender)s")
        values["gender"] = filters.get("gender")

    if filters.get("status"):
        conditions.append("s.status = %(status)s")
        values["status"] = filters.get("status")

    if filters.get("custom_status"):
        conditions.append("s.custom_status = %(custom_status)s")
        values["custom_status"] = filters.get("custom_status")

    if filters.get("grade"):
        conditions.append("s.grade LIKE %(grade)s")
        values["grade"] = f"%{filters.get('grade')}%"

    if filters.get("from_dob"):
        conditions.append("s.date_of_birth >= %(from_dob)s")
        values["from_dob"] = filters.get("from_dob")

    if filters.get("to_dob"):
        conditions.append("s.date_of_birth <= %(to_dob)s")
        values["to_dob"] = filters.get("to_dob")

    if filters.get("min_percentage"):
        conditions.append("s.custom_percentage >= %(min_percentage)s")
        values["min_percentage"] = filters.get("min_percentage")

    if filters.get("max_percentage"):
        conditions.append("s.custom_percentage <= %(max_percentage)s")
        values["max_percentage"] = filters.get("max_percentage")

    where_clause = " AND ".join(conditions)
    if where_clause:
        where_clause = "WHERE " + where_clause

    # Fetch report data
    query = f"""
        SELECT
            s.student_id,
            s.name1,
            s.gender,
            s.date_of_birth,
            s.status,
            s.notes,
            s.custom_percentage,
            s.custom_status,
            s.grade
        FROM `tabStudent` s
        {where_clause}
    """
    data = frappe.db.sql(query, values, as_dict=True)

    # Chart: distribution of Custom Status
    status_count = {}
    for row in data:
        st = row.get("custom_status") or "Not Set"
        status_count[st] = status_count.get(st, 0) + 1

    chart = {
        'data': {
            'labels': list(status_count.keys()),
            'datasets': [{'name': 'Students', 'values': list(status_count.values())}]
        },
        'type': 'pie'
    }

    # Report Summary
    total_students = len(data)
    perc_values = [flt(r.get("custom_percentage")) for r in data if r.get("custom_percentage")]
    avg_percentage = sum(perc_values) / len(perc_values) if perc_values else 0

    report_summary = [
        {"label": "Total Students", "value": total_students, "datatype": "Int"},
        {"label": "Average %", "value": avg_percentage, "datatype": "Percent"},
    ]

    return columns, data, None, chart, report_summary
