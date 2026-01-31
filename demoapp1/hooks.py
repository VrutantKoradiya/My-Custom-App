from demoapp1.demo_module.Email_Hooks import get_sender_details
from demoapp1.demo_module.File_Hook import before_write_file, write_file
from demoapp1.demo_module.install_uninstall_migrate_Hooks import after_migrate, after_uninstall, before_migrate, before_uninstall
from frappe import clear_cache


app_name = "demoapp1"
app_title = "Demo App"
app_publisher = "vrutant"
app_description = "this is demo app"
app_email = "vrutantpatel999@gmail.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "demoapp1",
# 		"logo": "/assets/demoapp1/logo.png",
# 		"title": "Demo App",
# 		"route": "/demoapp1",
# 		"has_permission": "demoapp1.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css =     "/assets/demoapp1/css/custom_desk.css"
# app_include_js =       "/assets/demoapp1/js/custom_desk.js" 

# include js, css files in header of web template
# web_include_css = "/assets/demoapp1/css/demoapp1.css"
# web_include_js = "/assets/demoapp1/js/demoapp1.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "demoapp1/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
doctype_js = {
      "Customer" : "override.js"
 }

doctype_list_js = {
    "Student": "public/js/student_list.js",
    "Customer": "public/js/customer_list.js"
}

# doctype_list_js = {"Student" : "public/js/student_list.js"}   
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "demoapp1/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "demoapp1.utils.jinja_methods",
# 	"filters": "demoapp1.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "demoapp1.install.before_install"
# after_install = "demoapp1.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "demoapp1.uninstall.before_uninstall"
# after_uninstall = "demoapp1.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "demoapp1.utils.before_app_install"
# after_app_install = "demoapp1.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "demoapp1.utils.before_app_uninstall"
# after_app_uninstall = "demoapp1.utils.after_app_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "demoapp1.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

override_doctype_class = {
	# "ToDo": "custom_app.overrides.CustomToDo"
      # "Item": "demoapp1.override.VRUTANTItem",
      "Purchase Order":"demoapp1.override.NewPurchaseOrder"
}

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
	# "*": {
	# 	"on_update": "method",
	# 	"on_cancel": "method",
	# 	"on_trash": "method"
	# }
      # "Item":{
      #       "validate": "demoapp1.override.ChangingITEMcode"
      # },

      "Student":{
            "validate":"demoapp1.override.validateStatus",
            # "on_update":"demoapp1.email.sendEmail",
            "before_save":"demoapp1.override.recalculatedPercentage",
            
      },
      "Customer":{
            "validate":["demoapp1.override.CustomerGroupCount", "demoapp1.override.unique_alphanumeric_code"] ,
            "on_delete":"demoapp1.override.update_group_count_on_delete"
          
      },
      "Sales Order":{
            "after_insert":"demoapp1.override.setDiscountPercentage"
      }
}

#Scheduled Tasks
# ---------------

scheduler_events = {
	# "all": [
	# 	"demoapp1.tasks.all"
	# ],
	# "daily": [
	# 	"demoapp1.tasks.daily",
      #       "demoapp1.override.update_status_of_inactive_students"
            
	# ],
	# "hourly": [
	# 	"demoapp1.tasks.hourly"
	# ],
	# "weekly": [
	# 	"demoapp1.tasks.weekly"
	# ],
	# "monthly": [
	# 	"demoapp1.tasks.monthly"
	# ],
	"cron":{
		"* * * * *":[
			"demoapp1.tasks.cronjob"
		],
            "0 14 * * *": [  
            "demoapp1.week_tasks.fix_customer_group_sequence"
        ]
	},
      
      
    
}

# Testing
# -------

# before_tests = "demoapp1.install.before_tests"

# Overriding Methods
# ------------------------------
#

override_whitelisted_methods = {
	#"frappe.desk.doctype.event.event.get_events": "demoapp1.event.get_events"
#      "demoapp1.demo_module.doctype.client_script_doc.client_script_doc.say_hellow" : "demoapp1.override.CustomWHITELISTexample",
     "erpnext.accounts.doctype.sales_invoice.sales_invoice.make_delivery_note":"demoapp1.demo_module.override.make_delivery_note",
}

#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "demoapp1.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["demoapp1.utils.before_request"]
# after_request = ["demoapp1.utils.after_request"]

# Job Events
# ----------
# before_job = ["demoapp1.utils.before_job"]
# after_job = ["demoapp1.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"demoapp1.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }


fixtures = [
      "Vechicle Type",
      "Vechile"
]

# if you have filter
# fixtures = [
#     {
#         "doctype": "Book Category",
#         "filters": [
#             ["name", "in", ["Fiction", "Science", "History", "Comics"]]
#         ]
#     }
# ]
# then run : bench export-fixtures




# my own hooks

# # testing
# test_hook = "This is test hooks value"
# test_hook2 = ["hello","world"]
# test_hook3 = {
#       "a":"for apple",
#       "b":"for ball",
#       "c":"for cat"
# }





#this all  execute in client script doc

sounds = [
    {"name": "fire", "src": "/assets/demoapp1/sounds/fn-five-seven-shot-90135.mp3", "volume": 0.2}  
]




# #install , uninstall ,migrate
# before_install = "demoapp1.demo_module.install_uninstall_migrate_Hooks.before_install"    
# after_install = "demoapp1.demo_module.install_uninstall_migrate_Hooks.after_install"


#after_install = "demoapp1.WorkFlow.slaesorder.SalesOrder_Workflow"


# before_uninstall = "demoapp1.demo_module.install_uninstall_migrate_Hooks.before_uninstall"
# after_uninstall = "demoapp1.demo_module.install_uninstall_migrate_Hooks.after_uninstall"

# before_migrate = "demoapp1.demo_module.install_uninstall_migrate_Hooks.before_migrate"
# after_migrate = "demoapp1.demo_module.install_uninstall_migrate_Hooks.after_migrate"

# before_tests = "demoapp1.demo_module.install_uninstall_migrate_Hooks.before_tests"


# before_write_file = "demoapp1.demo_module.File_Hook.before_write_file"
# write_file = "demoapp1.demo_module.File_Hook.write_file"
# delete_file_data_content = "demoapp1.demo_module.File_Hook.delete_file"



# get_sender_details = "demoapp1.demo_module.Email_Hooks.get_sender_details"



brand_html = '''
<div style="display:flex; align-items:center;">
    <img src="/assets/demoapp1/images/cursor-icon.png" style="height:30px; margin-right:10px;"/>
   Hello Vrutant's Family
</div>
'''



# extend_doctype_class = {
#     "Item": ["demoapp1.extend.ABCDcustom"]
# }


