from flask import Flask, request, jsonify
from classifier import classify_text
from database import init_db, insert_log
from datetime import datetime

app = Flask(__name__)
init_db()

request_log = []

@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data['content']

    classification, risk = classify_text(text)
    source = data.get("source", "local")
    user = data.get("user", "employee")
    department = data.get("department", "Security")
    channel = data.get("channel", source)
    policy = get_policy(classification, risk)
    action = get_action(risk, source)
    severity_score = get_severity_score(risk, classification, source)
    size_kb = int(data.get("size_kb", max(1, len(text) // 8)))

    insert_log(
        data['filename'],
        classification,
        risk,
        source,
        user,
        department=department,
        channel=channel,
        policy=policy,
        action=action,
        severity_score=severity_score,
        size_kb=size_kb,
    )

    # Detect burst (exfiltration)
    request_log.append(datetime.now())
    if len(request_log) > 10:
        print("⚠️ Data Exfiltration Detected!")

    # Insider misuse
    if user == "employee" and risk == "High":
        print("⚠️ Insider Threat Detected!")

    return jsonify({
        "classification": classification,
        "risk": risk,
        "policy": policy,
        "action": action,
        "severity_score": severity_score,
        "remediation": get_remediation(classification)
    })


def get_policy(classification, risk):
    if classification == "Financial Data":
        return "PCI Data Protection"
    if classification == "Credentials":
        return "Credential Exposure"
    if classification == "PII":
        return "Privacy Safeguard"
    if risk == "High":
        return "Critical Data Handling"
    if risk == "Medium":
        return "Internal Data Policy"
    return "General Monitoring"


def get_action(risk, source):
    if risk == "High":
        return "Blocked" if source in {"cloud", "email"} else "Quarantined"
    if risk == "Medium":
        return "Escalated Review"
    return "Allowed"


def get_severity_score(risk, classification, source):
    base_score = {"Low": 24, "Medium": 61, "High": 90}.get(risk, 30)

    if classification == "Credentials":
        base_score += 5
    if source == "cloud":
        base_score += 3

    return min(base_score, 100)


def get_remediation(classification):
    if "Financial" in classification:
        return "Encrypt & restrict access"
    elif "Credentials" in classification:
        return "Mask or remove sensitive data"
    elif "PII" in classification:
        return "Apply anonymization"
    else:
        return "No action needed"

if __name__ == "__main__":
    app.run(debug=True)
