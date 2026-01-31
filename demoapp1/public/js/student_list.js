frappe.listview_settings['Student'] = {
      // 1. Update the field name here
      add_fields: ['custom_status'], 
      
      get_indicator: function(doc) {
          
          // 2. Use doc.custom_status for all checks and text display
          const status = doc.custom_status;
  
          if (status === 'Excellent') {
              // Excellent status in blue
              return ['Excellent','yellow', 'custom_status', 'Excellent'];
          } else if (status === 'Pass') {
              // Pass status in lime green
              return ['Pass','red', 'custom_status', 'Pass'];
          } else if (status === 'Fail') {
              // Fail status in red
              return ['Fail', 'purple', 'custom_status', 'Fail'];
          }
          
          // Default case for any other status (like null or unknown)
          return [status || 'Unknown', 'darkgrey', 'custom_status', status || 'Unknown'];
      },
      
  };