#for install
def before_install():
    print("\n" + "-"*50)
    print("⚠️ [HOOK] demoapp1: BEFORE INSTALL RUNNING")
    print("-"*50 + "\n")

def after_install():
    print("\n" + "-"*50)
    print("✅ [HOOK] demoapp1: AFTER INSTALL COMPLETED")
    print("-"*50 + "\n")




#for uninstall
def before_uninstall():
    print("\n" + "-"*50)
    print("⚠️ [HOOK] demoapp1: BEFORE UNINSTALL RUNNING")
    print("-"*50 + "\n")

def after_uninstall():
    print("\n" + "-"*50)
    print("✅ [HOOK] demoapp1: AFTER UNINSTALL COMPLETED")
    print("-"*50 + "\n")


#for migrate
def before_migrate():
    print("\n" + "-"*50)
    print("⚠️ [HOOK] demoapp1: BEFORE MIGRATE RUNNING")
    print("-"*50 + "\n")

def after_migrate():
    print("\n" + "-"*50)
    print("✅ [HOOK] demoapp1: AFTER MIGRATE COMPLETED")
    print("-"*50 + "\n")



import frappe

def before_tests():
    print("\n" + "-"*50)
    print("⚡ [HOOK] demoapp1: BEFORE TESTS RUNNING")
    print("-"*50 + "\n")

    # Add default Customer
    if not frappe.db.exists("Customer", "Test Customer 494"):
        frappe.get_doc({
            "doctype": "Customer",
            "customer_name": "Test Customer 494",
            "customer_group": "Commercial",
            "territory": "India"
        }).insert(ignore_permissions=True)
        print("✅ Test Customer created")

  

