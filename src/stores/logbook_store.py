import datetime


def get_logbook_entries():
    import random

    entries = []
    base_time = datetime.datetime.now()

    for i in range(25):  # try with 0 to simulate empty
        delta_days = random.randint(0, 30)
        delta_seconds = random.randint(0, 86400)
        timestamp = base_time - datetime.timedelta(
            days=delta_days, seconds=delta_seconds
        )
        detected_count = random.randint(1, 10)

        entries.append(
            {
                "timestamp": timestamp,
                "detected_count": detected_count,
            }
        )

    entries.sort(key=lambda e: e["timestamp"], reverse=True)
    return entries
