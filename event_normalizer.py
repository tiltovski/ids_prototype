def normalize(event: dict) -> dict:
    return {
        "timestamp": event.get("timestamp"),
        "source": event.get("source"),
        "type": event.get("event_type"),
        "subject": event.get("user") or event.get("host"),
        "ip": event.get("ip"),
        "severity": event.get("severity", "medium")
    }