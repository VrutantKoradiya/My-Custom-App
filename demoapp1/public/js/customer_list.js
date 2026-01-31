frappe.listview_settings['Customer'] = {
	onload: function(listview) {
		listview.page.add_inner_button('Say Hello', function() {
		  frappe.msgprint(__('Hello! This is a custom message.'));
	    });
	    console.log("hello customer")
	},
	
  };