import frappe




#configurable schedular events
# event = frappe.new_doc('Scheduler Event')
# event.scheduled_against = "Senternce adding job"
# event.save()


# job = frappe.new_doc('Scheduled Job Type')
# job.frequency = "Cron"
# job.scheduler_event = event.name
# job.cron_format = "* * * * *"  
# event.method = "demoapp1.tasks.configurable_scheduler_events"
# job.save()

# print("value added")









#background job 
# frappe.enqueue(
#    'demoapp1.tasks.background_job',
#    queue="short",
#    timeout=60,
#    job_name="Adding A student Record"
# )
#this code is written in Scheduler Job Doc .js file because ,
#here is run this job manually from bench console but in real app we need to run automatically
#here we call using frappe.call()
    #Call it inside a method or API for ex. in a button handler or REST API







