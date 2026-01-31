frappe.ready(function () {
	// bind events here



frappe.web_form.validate = () => {
	const name = frappe.web_form.get_value("name1")
	if(!name){
		frappe.msgprint("ENter name please")
		
		return false;
	}
	x =  frappe.web_form.get_value("name1");
	frappe.msgprint(`name is ${x} yoyoyoyoyoyoyoyoy`)

 }

 frappe.web_form.on("name1", (field,value) => {
	console.log("Name1 changed to:", value);
	if (value.length < 3) {
	    frappe.msgprint("Name must be at least 3 characters");
	}
  });	


})




