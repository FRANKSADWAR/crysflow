import frappe
import random
import string
from frappe.utils import now_datetime, add_to_date

OTP_EXPIRY_SECONDS = 300  # 5 mins

def generate_otp(length=6):
    return ''.join(random.choices(string.digits, k=length))

def store_otp(user, otp):
    expiry = add_to_date(now_datetime(), seconds=OTP_EXPIRY_SECONDS)
    frappe.cache().set(f"otp:{user}", otp, expires_in_sec=OTP_EXPIRY_SECONDS)
    frappe.cache().set(f"otp_expiry:{user}", expiry.isoformat(), expires_in_sec=OTP_EXPIRY_SECONDS)

def get_otp(user):
    return frappe.cache().get(f"otp:{user}")

def send_otp_sms(phone_number, otp):
    from frappe.core.doctype.sms_settings.sms_settings import get_sms_config
    import requests

    config = get_sms_config()

    params = {
        config.message_parameter: f"Your ERP login OTP is: {otp}",
        config.receiver_parameter: phone_number
    }

    for p in config.static_parameters:
        params[p.parameter] = p.value

    try:
        response = requests.get(config.sms_gateway_url, params=params)
        response.raise_for_status()
        return {"status": "success"}
    except Exception as e:
        frappe.log_error(str(e), "OTP SMS Send Error")
        return {"status": "error", "error": str(e)}
