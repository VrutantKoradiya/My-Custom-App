frappe.query_reports["Student Script Report"] = {
	"filters": [
	    {
		  "fieldname": "student_id",
		  "label": "Student ID",
		  "fieldtype": "Int"
	    },
	    {
		  "fieldname": "name1",
		  "label": "Name",
		  "fieldtype": "Data"
	    },
	    {
		  "fieldname": "gender",
		  "label": "Gender",
		  "fieldtype": "Select",
		  "options": ["", "Male", "Female"]
	    },
	    {
		  "fieldname": "status",
		  "label": "Status",
		  "fieldtype": "Select",
		  "options": ["", "Active", "Inactive"]
	    },
	    {
		  "fieldname": "custom_status",
		  "label": "Custom Status",
		  "fieldtype": "Select",
		  "options": ["", "Fail", "Pass", "Excellent"]
	    },
	    {
		  "fieldname": "grade",
		  "label": "Grade",
		  "fieldtype": "Data"
	    },
	    {
		  "fieldname": "from_dob",
		  "label": "From DOB",
		  "fieldtype": "Date"
	    },
	    {
		  "fieldname": "to_dob",
		  "label": "To DOB",
		  "fieldtype": "Date"
	    },
	    {
		  "fieldname": "min_percentage",
		  "label": "Minimum Percentage",
		  "fieldtype": "Percent"
	    },
	    {
		  "fieldname": "max_percentage",
		  "label": "Maximum Percentage",
		  "fieldtype": "Percent"
	    }
	]
  };
  