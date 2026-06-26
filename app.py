from flask import Flask, jsonify, request

app = Flask(__name__)


@app.route("/")
def home():
    return "Ticket Sorter API Running"


@app.route("/health")
def health():
    return jsonify({
        "status": "ok"
    })


@app.route("/sort-ticket", methods=["POST"])
def sort_ticket():

    data = request.get_json()

    ticket_id = data["ticket_id"]
    message = data["message"].lower()

    case_type = "other"
    severity = "low"
    department = "customer_support"
    human_review_required = False
    confidence = 0.70

    # Wrong Transfer
    if "wrong number" in message or "wrong recipient" in message:
        case_type = "wrong_transfer"
        severity = "high"
        department = "dispute_resolution"
        human_review_required = True
        confidence = 0.95

    # Payment Failed
    elif "payment failed" in message or "balance deducted" in message:
        case_type = "payment_failed"
        severity = "high"
        department = "payments_ops"
        confidence = 0.92

    # Refund
    elif "refund" in message:
        case_type = "refund_request"
        severity = "low"
        department = "customer_support"
        confidence = 0.90

    # Phishing
    elif "otp" in message or "pin" in message or "password" in message:
        case_type = "phishing_or_social_engineering"
        severity = "critical"
        department = "fraud_risk"
        human_review_required = True
        confidence = 0.98

    return jsonify({
        "ticket_id": ticket_id,
        "case_type": case_type,
        "severity": severity,
        "department": department,
        "agent_summary": message[:100],
        "human_review_required": human_review_required,
        "confidence": confidence
    })


if __name__ == "__main__":
    app.run(debug=True)