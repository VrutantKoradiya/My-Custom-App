

frappe.pages['demo'].on_page_load = function (wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: 'Hello World',
		single_column: true
	});


	// Primary Action
	page.set_primary_action('Add Student', function () {
		frappe.new_doc("Student");
	}, 'add');

	// Secondary Action
	page.set_secondary_action('Refresh', function () {
		frappe.msgprint("Refreshed!");
	}, 'refresh');

	// Indicator
	page.set_indicator('Active', 'green');

	// add a field . here i add select field 
	let class_filter = page.add_field({
		fieldname: 'class_name',
		label: 'Class',
		fieldtype: 'Select',
		options: ['Class 10', 'Class 11', 'Class 12'],
		change: function () {
			frappe.show_alert("Selected: " + class_filter.get_value());
		}
	});


	// Use append instead of html (so fields remain visible)
	$(page.body).append(`
    <div>
        <h3>Welcome!</h3>
        <p>Use filters and actions above.</p>
        <div id="result"></div>
    </div>
`);



	//rede simple template
	$(frappe.render_template("hello_world", {})).appendTo(page.body);

	// Render template with dynamic data
	$(frappe.render_template("hello", {
		user: frappe.session.user_fullname,
		total: 125
	})).appendTo(page.body);



	//Using frappe.render_template() (JS side) //dont use because it hides other data.... because here we use 
	// let html = frappe.render_template("hello", {
	// 	user: "John Doe",
	// 	total: 150
	//   });
	//   $(page.body).html(html);





	//You can manipulate HTML dynamically with jQuery.
	// Append new item
	$("#student-list").append("This are the all students");




	//add menu item
	// add a normal menu item
	page.add_menu_item('Send Email', () => frappe.msgprint("sending an email"))

	// add a standard menu item
	page.add_menu_item('Send Friend REquest', () => frappe.msgprint("sending an friend request"), true)



	//add action item
	page.add_action_item('Delete', () => frappe.msgprint("deleting an record"))
	page.add_action_item('Send Email', () => frappe.msgprint("sending an email"))


	// add a normal inner button
	page.add_inner_button('inner button', () => frappe.msgprint("updating an email"))
	page.add_inner_button('Update post', () => frappe.msgprint("update post"), 'Inner Menu')
	page.add_inner_button('Update reel', () => frappe.msgprint("update reel"), 'Inner Menu')



	// change type of ungrouped button
page.change_inner_button_type('inner button Posts', null, 'primary');

// change type of a button in a group
page.change_inner_button_type('Update post', 'Inner Menu', 'danger');



















}










