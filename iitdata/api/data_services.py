import frappe

@frappe.whitelist()
def say_hello():
    """
    Returns a simple greeting message.
    """
    return "Hello, world! This is a Frappe API greeting."

    import json # Import json for cleaner log output if needed, but frappe.log_error handles dicts fine

@frappe.whitelist()
def get_data():
    """
    Fetches a list of Customers from the Frappe ORM and logs the result 
    directly to the bench server logs for debugging.
    """
    try:
        # --- 1. Use the ORM (frappe.get_all) ---
        # Fetch up to 5 customers who are currently set to 'Lead' status.
        customer_list = frappe.get_all(
            doctype='institutional_profile', 
            limit=5,
            order_by='creation desc'
        )

        # --- 2. Log the results to the server console/logs ---
        log_message = f"Query Results for Customer (Status=Lead): {len(customer_list)} records found."
        frappe.log_error(message=log_message, title="CRM DEBUG LOG")
        
        # Log the actual data structure
        frappe.log_error(message=customer_list, title="CUSTOMER DATA")

        # --- 3. Return a confirmation message (optional for API) ---
        return {
            "status": "Log Success",
            "count": len(customer_list),
            "log_location": "Check bench/logs/worker.error.log"
        }

    except Exception as e:
        # Log any errors that occur during the query
        frappe.log_error(message=str(e), title="ORM Query Failed")
        return frappe.utils.error_response('Query Error', str(e))