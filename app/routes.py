from flask import Blueprint, request, jsonify
from config import API_KEY
from app.services import email_service, sms_service, slack_service
from app.models import log_notification, get_logs

bp = Blueprint("routes", __name__)

def check_api_key(req):
    return req.headers.get("X-API-Key") == API_KEY

@bp.route("/", methods=["GET"])
def index():
    return {"msg": "Notifications Hub running. Try /healthz, /notify, /logs"}, 200

@bp.route("/healthz", methods=["GET"])
def healthz():
    return jsonify({
        "status": "ok",
        "channels": ["email","sms","slack"]
    }),200

@bp.route("/notify", methods=["POST"])
def notify():
    if not check_api_key(request):
        return jsonify({"error":"Unauthorized"}),401

    data = request.json or {}
    channel = data.get("channel")
    to = data.get("to")
    subject = data.get("subject","")
    message = data.get("message","")

    try:
        if channel == "email":
            email_service.send_email(to, subject, message)
        elif channel == "sms":
            sms_service.send_sms(to, message)
        elif channel == "slack":
            slack_service.send_slack(message)
        else:
            return jsonify({"error":"Invalid channel"}),400

        log_notification(channel,to,message,"sent")
        return jsonify({"status":"queued"})
    except Exception as e:
        log_notification(channel,to,message,"failed")
        return jsonify({"error":str(e)}),500

@bp.route("/send-test-email", methods=["POST"])
def send_test_email():
    if not check_api_key(request):
        return jsonify({"error":"Unauthorized"}),401

    data = request.json or {}
    to = data.get("to")
    if not to:
        return jsonify({"error":"Missing 'to' field"}),400

    try:
        email_service.send_email(to,"Test Email from Notifications Hub",
                                 "✅ This is a test email. Your SMTP setup works!")
        log_notification("email",to,"test email","sent")
        return jsonify({"status":"sent","to":to})
    except Exception as e:
        log_notification("email",to,"test email","failed")
        return jsonify({"status":"failed","error":str(e)}),500

@bp.route("/logs", methods=["GET"])
def logs():
    if not check_api_key(request):
        return jsonify({"error":"Unauthorized"}),401
    limit = int(request.args.get("limit",10))
    return jsonify(get_logs(limit))
