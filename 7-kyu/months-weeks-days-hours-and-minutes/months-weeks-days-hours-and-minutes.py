def minutes_to_text(minutes: int) -> str:
    MINUTE = 1
    HOUR = 60
    DAY = 24 * HOUR
    WEEK = 7 * DAY
    MONTH = 4 * WEEK
    SINGULAR, PLURAL = 0, 1
​
    durations = {
        "month": ["month", "months", MONTH],
        "week": ["week", "weeks", WEEK],
        "day": ["day", "days", DAY],
        "hour": ["hour", "hours", HOUR],
        "minute": ["minute", "minutes", MINUTE],
    }
    n_values: dict[str, int] = {}
    for i in durations:
        i_duration = int(durations[i][2])
        n_values[i] = minutes // i_duration
        minutes = minutes % i_duration
​
    ahead = False
    result = ""
    for key, value in durations.items():
        duration = n_values[key]
        if duration > 0:
            result += " " if ahead else ""
            result += f"{duration} {value[PLURAL] if duration > 1 else value[SINGULAR]}"
            ahead = True
​
    return result