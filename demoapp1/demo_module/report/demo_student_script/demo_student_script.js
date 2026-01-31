// Copyright (c) 2025, vrutant and contributors
// For license information, please see license.txt

frappe.query_reports["Demo Student Script"] = {
	"filters": [
		{
			"label":__("Name"),
			"fieldname":"name1",
			"fieldtype":"Data"

		},
		{
			"label":__("Date of birth"),
			"fieldname":"date_of_birth",
			"fieldtype":"Date"

		},
		{
			"label":__("Percentage"),
			"fieldname":"custom_percentage",
			"fieldtype":"Percent"

		}

 
	]
};
