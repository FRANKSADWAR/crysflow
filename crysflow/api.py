import frappe
from frappe import _
from crysflow.utils import send_sms

@frappe.whitelist(allow_guest=False)
def get_items():
    items = frappe.get_all(
        "Item",
        fields=["name", "item_name", "item_group", "stock_uom"]
    )
    return items


@frappe.whitelist(allow_guest=True)
def send_sms_otp(otpsecret, token=None, phone_no=None):
    frappe.log_error(f"OTP Hook Triggered: {phone_no}, Token: {token}", "OTP DEBUG")

    if not phone_no:
        user = frappe.form_dict.get("usr")
        if not user:
            frappe.throw("User not specified")
        phone_no = frappe.db.get_value("User", user, "mobile_no") or frappe.throw("No mobile number set")

    result = send_sms(phone_no, f"Your login OTP is: {token}")
    if result.get("status") != "success":
        frappe.throw("SMS sending failed")

    return True