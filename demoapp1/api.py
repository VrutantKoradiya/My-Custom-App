import frappe

@frappe.whitelist()
def add_numbers(a,b):
    return a + b



@frappe.whitelist()
def backgroundjob():
    
    frappe.enqueue(
   'demoapp1.tasks.background_job',
   queue="default",
   timeout=60,
   job_name="only print in looger 2.0",
   )
    return "background job is running"



#feature in library management
@frappe.whitelist()
def get_author_articles(author):
    articles = frappe.db.sql(f""" SELECT article_name FROM `tabArticle` WHERE author = '{author}'   """, as_dict=True)
    return articles

              
                  
  


# #for juhi mam task   
# @frappe.whitelist()
# @frappe.validate_and_sanitize_search_inputs
# def get_sorted_doctypes(doctype, txt, searchfield, start, page_len, filters):
#     return frappe.db.sql("""
#         SELECT name
#         FROM `tabDocType`
        
#         ORDER BY name DESC
        
#     """)

  
   

      