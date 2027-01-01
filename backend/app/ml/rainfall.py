from datetime import date


def detect_rainfall(day: date, value: float, history: list[tuple[date, float]]):
    """Return (percentile, severity) for unusually heavy rain."""
    if value < 10:
        return None, None
    target = day.timetuple().tm_yday
    wet = []
    for past_day, past_value in history:
        gap = abs(past_day.timetuple().tm_yday - target)
        if past_day.year < day.year and min(gap, 365 - gap) <= 15 and past_value >= 1:
            wet.append(past_value)

    if len(wet) < 30:
        return None, None
    percentile = 100 * sum(item < value for item in wet) / len(wet)
    if percentile >= 99.5:
        return percentile, "high"
    if percentile >= 98:
        return percentile, "medium"
    if percentile >= 95:
        return percentile, "low"
    return percentile, None