import random
import time

import requests


STREAM_EVENTS = [
    {
        "filename": "q1_finance_extract.xlsx",
        "content": "Client payment card 4567123412341234 and settlement batch for Q1.",
        "source": "cloud",
        "channel": "cloud",
        "user": "priya.nair",
        "department": "Finance",
    },
    {
        "filename": "vpn_credentials.txt",
        "content": "vpn_user=ops_admin password=Summer2026! rotate immediately",
        "source": "endpoint",
        "channel": "endpoint",
        "user": "arjun.mehta",
        "department": "IT Operations",
    },
    {
        "filename": "customer_contacts.csv",
        "content": "Customer emails: tanvi@company.com, jason@buyer.com, maria@partner.com",
        "source": "email",
        "channel": "email",
        "user": "nina.singh",
        "department": "Sales",
    },
    {
        "filename": "engineering_notes.txt",
        "content": "Draft architecture notes for internal release timeline and deployment plan.",
        "source": "endpoint",
        "channel": "endpoint",
        "user": "dev.user",
        "department": "Engineering",
    },
    {
        "filename": "employee_export.json",
        "content": "Employee personal data with emergency contact email and HR remarks.",
        "source": "cloud",
        "channel": "cloud",
        "user": "meera.kapoor",
        "department": "HR",
    },
    {
        "filename": "legal_case_digest.docx",
        "content": "Confidential merger summary and outside counsel notes for board review.",
        "source": "email",
        "channel": "email",
        "user": "legal.ops",
        "department": "Legal",
    },
    {
        "filename": "marketing_brief.md",
        "content": "Public campaign brief, launch window, and approved social copy.",
        "source": "local",
        "channel": "web",
        "user": "marketing.lead",
        "department": "Marketing",
    },
    {
        "filename": "support_ticket_dump.csv",
        "content": "Customer issue log with phone, email, and device identifiers.",
        "source": "cloud",
        "channel": "api",
        "user": "support.agent",
        "department": "Support",
    },
]


def generate_event():
    event = random.choice(STREAM_EVENTS).copy()
    event["size_kb"] = random.randint(18, 980)

    if random.random() < 0.25:
        event["user"] = random.choice(
            ["contractor01", "guest.user", "finance.temp", "vendor.ext"]
        )

    return event


while True:
    payload = generate_event()

    try:
        requests.post("http://127.0.0.1:5000/analyze", json=payload, timeout=5)
    except requests.RequestException as exc:
        print(f"Stream error: {exc}")

    time.sleep(random.uniform(1.2, 2.4))
