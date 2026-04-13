def show_alert(event, alerts):

    if len(alerts) == 0:
        print("🟢 SAFE: Normal Activity")

    else:
        print("🚨 ALERT GENERATED")

        for a in alerts:
            if "Night" in a or "Empty House" in a:
                level = "🔴 HIGH RISK"
            else:
                level = "🟡 MEDIUM RISK"

            print(f"{level} → {a}")
from plyer import notification

def show_alert(event, result):

    message = f"{result['level']} | Score: {result['score']}"

    print(f"\n[{event['time']}] {message}")

    for alert in result["alerts"]:
        print(f"→ {alert}")

    # 🔔 Desktop notification
    notification.notify(
        title="Home Security Alert",
        message=message,
        timeout=5
    )
    import requests
import requests

TOKEN = "8068046796:AAG2sW61soLM2p-hz11FNokBTZybNhuks70"
CHAT_ID = "7482147509"

def send_mobile_alert(message):

    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"

    requests.post(
        url,
        data={
            "chat_id": CHAT_ID,
            "text": message
        }
    )
    print("\n📱 MOBILE ALERT SENT")
    print(f"→ {message}")

    # simulate API call log
    print("→ API CALL: Pushover/Telegram triggered")
    