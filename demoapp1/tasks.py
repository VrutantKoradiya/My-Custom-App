import frappe
import random

#here frappe.msgprint is not working because background jobs 
# frappe.msgprint is only meant to show messages in the Frappe web interface. It only works when the code is executed 
# in the context of a web request (like in a form, button click, or API call from the browser).

# If your functions (daily, hourly, weekly, etc.) are called by Frappe’s scheduler (background jobs / cron jobs),
# there’s no web interface to show a popup message. So frappe.msgprint doesn’t do anything—you won’t see any message.




# def all():
#     subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#     verbs = ["writes", "builds", "creates", "solves", "tests"]
#     objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#     sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#     a = frappe.new_doc('Scheduler Job Doc')
#     a.sentence = sentence + " all"
#     a.save()

    

# def daily():
#     subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#     verbs = ["writes", "builds", "creates", "solves", "tests"]
#     objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#     sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#     a = frappe.new_doc('Scheduler Job Doc')
#     a.sentence = sentence + " daily"
#     a.save()

    

# def hourly():
#       subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#       verbs = ["writes", "builds", "creates", "solves", "tests"]
#       objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#       sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#       a = frappe.new_doc('Scheduler Job Doc')
#       a.sentence = sentence + " hourly "
#       a.save()

#       frappe.msgprint("called event called")
# def weekly():
#       subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#       verbs = ["writes", "builds", "creates", "solves", "tests"]
#       objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#       sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#       a = frappe.new_doc('Scheduler Job Doc')
#       a.sentence = sentence + " weekly "
#       a.save()

#       frappe.msgprint("called event called")
      
# def monthly():
#       subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#       verbs = ["writes", "builds", "creates", "solves", "tests"]
#       objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#       sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#       a = frappe.new_doc('Scheduler Job Doc')
#       a.sentence = sentence + " monthly "
#       a.save()

#       frappe.msgprint("called event called")

# def cronjob():
#       subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#       verbs = ["writes", "builds", "creates", "solves", "tests"]
#       objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#       sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#       a = frappe.new_doc('Scheduler Job Doc')
#       a.sentence = sentence + " cron "
#       a.save()

    


# def configurable_scheduler_events():
#       subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
#       verbs = ["writes", "builds", "creates", "solves", "tests"]
#       objects = ["a program", "an app", "a website", "a puzzle", "a report"]
#       sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

#       a = frappe.new_doc('Scheduler Job Doc')
#       a.sentence = sentence + " Configurable Scheduler Events "
#       a.save()

#       frappe.msgprint("called event called")



def background_job():
      subjects = ["The cat", "A developer", "My friend", "The robot", "Our team"]
      verbs = ["writes", "builds", "creates", "solves", "tests"]
      objects = ["a program", "an app", "a website", "a puzzle", "a report"]
      sentence = f"{random.choice(subjects)} {random.choice(verbs)} {random.choice(objects)}."

      a = frappe.new_doc('Scheduler Job Doc')
      a.sentence = sentence + " From frappe.queue() "
      a.insert()
      frappe.db.commit()
   

   


