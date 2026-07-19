from datetime import datetime
import pytz


def get_market_session():

    utc = pytz.UTC

    now = datetime.now(utc)

    hour = now.hour

    if 0 <= hour < 7:
        return "Asian"

    elif 7 <= hour < 13:
        return "London"

    elif 13 <= hour < 21:
        return "New York"

    return "Closed"