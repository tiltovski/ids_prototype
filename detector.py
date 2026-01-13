from collections import defaultdict

def detect_account_compromise(events):
    failed = defaultdict(int)
    incidents = []

    for event in events:
        if event["type"] == "login_failed":
            failed[(event["subject"], event["ip"])] += 1

        if event["type"] == "login_success":
            key = (event["subject"], event["ip"])
            if failed[key] >= 2:
                incidents.append({
                    "type": "Account compromise",
                    "object": event["subject"],
                    "ip": event["ip"],
                    "severity": "high"
                })

    return incidents

def detect_malware(events):
    incidents = []

    for event in events:
        if event["type"] == "malware_detected" and event["severity"] == "high":
            incidents.append({
                "type": "Malware infection",
                "object": event["subject"],
                "severity": "critical"
            })

    return incidents
