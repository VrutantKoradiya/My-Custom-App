import frappe

def fix_customer_group_sequence():
    #Get all customer groups
    groups = frappe.get_all("Customer Group", pluck="name")

    for group in groups:
        #Get all customers for this group, sorted by creation
        customers = frappe.get_all(
            "Customer",
            filters={"customer_group": group},          # your group field
            fields=["name"],
            order_by="creation asc"
        )

        #Assign correct sequence (1, 2, 3, ...)
        for i, cust in enumerate(customers, start=1):
            frappe.db.set_value(
                "Customer",
                cust.name,
                "custom_customer_group_count",          # your sequence field
                i
            )

    
    frappe.db.commit()
    print("done dona done")


# bench --site demosite1.com execute demoapp1.week_tasks.fix_customer_group_sequence