


import frappe


@frappe.whitelist()
def get_customers_groupwise(**data):
    try:
        # Filter applied from code
        customers = frappe.get_all(
            "Customer",
            filters={"customer_group": data.get("filter_customer_group") },
            fields=["name", "customer_group","custom_customer_group_count"],
            order_by="custom_customer_group_count asc"
        )
        return {"data": customers}
    except Exception as e:
        return {"error": str(e)}



