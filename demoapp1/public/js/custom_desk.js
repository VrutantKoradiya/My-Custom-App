
    // Add a custom keyboard shortcut
    frappe.ui.keys.add_shortcut({
        shortcut: 'ctrl+shift+f',        // Shortcut key
        description: 'frappe hello',   // Appears in Help > Keyboard Shortcuts
        action: () => {
            
            frappe.msgprint("Namaste From Frappe");
        }
    });

