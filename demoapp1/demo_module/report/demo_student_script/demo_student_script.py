import frappe
from frappe import _

def execute(filters=None):
    columns = []
    data = []

    # 1️⃣ Get all students
    students = frappe.db.get_all(
        'Student',
        fields=["name1", "gender", "date_of_birth", "custom_percentage", "custom_status", "name"],
        filters=filters
    )

    # 2️⃣ Prepare a set of all subjects across all students (child table: Child Student Marks)
    all_subjects = set()
    for student in students:
        child_rows = frappe.db.get_all(
            'Child Student Marks',  # child table doctype
            fields=['subject_name', 'marks'],
            filters={'parent': student.name, 'parenttype': 'Student', 'parentfield': 'student_marks'}
        )
        for row in child_rows:
            all_subjects.add(row['subject_name'])

    all_subjects = sorted(list(all_subjects))  # Sort subjects alphabetically

    # 3️⃣ Define columns: parent columns + dynamic child columns
    columns = [
        {"label": _("Name"), "fieldname": "name1", "fieldtype": "Data"},
        {"label": _("Gender"), "fieldname": "gender", "fieldtype": "Select"},
        {"label": _("Date of birth"), "fieldname": "date_of_birth", "fieldtype": "Date"},
        {"label": _("Percentage"), "fieldname": "custom_percentage", "fieldtype": "Percent"},
        {"label": _("Status"), "fieldname": "custom_status", "fieldtype": "Select"},
    ]

    # Add child table subjects as dynamic columns
    for subject in all_subjects:
        columns.append({
            "label": _(subject),
            "fieldname": subject.replace(" ", "_").lower(),  # convert to valid fieldname
            "fieldtype": "Int"
        })

    # 4️⃣ Prepare data rows
    for student in students:
        row = {
            "name1": student.name1,
            "gender": student.gender,
            "date_of_birth": student.date_of_birth,
            "custom_percentage": student.custom_percentage,
            "custom_status": student.custom_status
        }

        # Initialize all subject columns with empty value
        for subject in all_subjects:
            row[subject.replace(" ", "_").lower()] = None

        # Fetch child table data for this student
        child_rows = frappe.db.get_all(
            'Child Student Marks',  # child table doctype
            fields=['subject_name', 'marks'],
            filters={'parent': student.name, 'parenttype': 'Student', 'parentfield': 'student_marks'}
        )

        for child in child_rows:
            row[child['subject_name'].replace(" ", "_").lower()] = child['marks']

        data.append(row)

    # 5️⃣ Summary
    total_male = sum(1 for d in students if d['gender'] == "Male")
    total_female = sum(1 for d in students if d['gender'] == "Female")

    report_summary = [
        {"value": total_male, "indicator": "Blue", "label": _("Total Male"), "datatype": "Int"},
        {"value": total_female, "indicator": "Red", "label": _("Total Female"), "datatype": "Int"}
    ]

    # 6️⃣ Chart
    chart = {
        "data": {
            "labels": ["Male", "Female"],
            "datasets": [{"name": _("Students Doctype"), "values": [total_male, total_female]}]
        },
        "type": "pie",
        "title": _("Students by Gender")
    }

    return columns, data, None, chart, report_summary
