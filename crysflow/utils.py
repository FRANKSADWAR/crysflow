# crysflow/utils.py
import frappe
import requests

def send_sms(phone_number, message):
    config = frappe.get_site_config()

    params = {
        "issn": config.sms_issn,
        "msisdn": phone_number,
        "text": message,
        "username": config.sms_username,
        "password": config.sms_api_key
    }

    try:
        response = requests.get(config.sms_base_url, params=params, timeout=10)
        response.raise_for_status()
        return {"status": "success", "response": response.text}
    except Exception as e:
        frappe.log_error(str(e), "SMS Send Error")
        return {"status": "error", "error": str(e)}
