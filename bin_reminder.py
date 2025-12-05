import os
import requests
from datetime import datetime, timedelta
from icalendar import Calendar
from dotenv import load_dotenv

load_dotenv()

# Constants
ICS_URL = "https://www.awista-kommunal.de/abfallkalender/0cddb052-075c-4336-bdb3-d80dc3cdd2bb/calendar.ics"
SIGNAL_API_URL = os.getenv("SIGNAL_API_URL")
PHONE_NUMBER = os.getenv("PHONE_NUMBER")

# Groups
DEV_GROUP = os.getenv("DEV_GROUP")
PROD_GROUP = os.getenv("PROD_GROUP")

# Select which group to use (ACTIVE_GROUP can be "DEV_GROUP" or "PROD_GROUP")
ACTIVE_GROUP = DEV_GROUP if os.getenv("ACTIVE_GROUP") == "DEV_GROUP" else PROD_GROUP


# Emoji mapping for waste types
WASTE_EMOJIS = {
    "Restmüll": "⚫",
    "Wertstofftonne": "🟡",
    "Papier": "🔵",
    "Weihnachtsbaum": "🎄",
}

# Ignored waste types
IGNORED_TYPES = ["Bioabfall"]


def get_tomorrow_events():
    """Download ICS and find tomorrow's events."""
    response = requests.get(ICS_URL)
    response.raise_for_status()
    
    cal = Calendar.from_ical(response.content)
    target_date = (datetime.now() + timedelta(days=4)).date()
    
    events = []
    for component in cal.walk():
        if component.name == "VEVENT":
            event_date = component.get("dtstart").dt
            if event_date == target_date:
                summary = str(component.get("summary"))
                # Skip ignored types
                if any(ignored in summary for ignored in IGNORED_TYPES):
                    continue
                events.append(summary)
    
    return events, target_date


def format_event(event):
    """Add emoji to event based on waste type."""
    for waste_type, emoji in WASTE_EMOJIS.items():
        if waste_type in event:
            return f"{emoji} {event}"
    return f"🗑️ {event}"


def send_signal_message(message):
    """Send message via Signal API."""
    payload = {
        "message": message,
        "number": PHONE_NUMBER,
        "recipients": [ACTIVE_GROUP]
    }
    headers = {"content-type": "application/json"}
    response = requests.post(SIGNAL_API_URL, json=payload, headers=headers)
    return response


def main():
    events, target_date = get_tomorrow_events()
    
    if events:
        date_str = target_date.strftime("%d.%m.")
        event_list = "\n".join(format_event(e) for e in events)
        message = f"🗑️-bot: Reminder for tomorrow {date_str}\n{event_list}"
        send_signal_message(message)
        print(f"Sent reminder for {len(events)} event(s)")
    else:
        print("No events tomorrow")


if __name__ == "__main__":
    main()

