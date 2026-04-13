from patterns import evaluate_risk
from alerts import show_alert

def process_events(event_list):

    for event in event_list:

        print("\n========================")
        print(f"[{event['time']}] EVENT PROCESSING")
        print("========================")

        result = evaluate_risk(event)

        show_alert(event, result)