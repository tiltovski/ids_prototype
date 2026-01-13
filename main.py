from event_collector import collect_events
from event_normalizer import normalize
from detector import detect_account_compromise, detect_malware
from responder import get_playbook

raw_events = collect_events("events.json")
events = [normalize(e) for e in raw_events]

incidents = []
incidents += detect_account_compromise(events)
incidents += detect_malware(events)

for incident in incidents:
    print("\nОбнаружен инцидент:")
    print(incident)
    print("Плейбук реагирования:")
    for step in get_playbook(incident):
        print("-", step)
