
def predict_category(description):

    text = description.lower()

    if any(word in text for word in [
        "pothole", "road", "street", "traffic"
    ]):
        return "Roads"

    elif any(word in text for word in [
        "garbage", "waste", "dustbin", "dirty"
    ]):
        return "Sanitation"

    elif any(word in text for word in [
        "water", "leakage", "pipeline", "drainage"
    ]):
        return "Water"

    elif any(word in text for word in [
        "electricity", "streetlight", "light", "power"
    ]):
        return "Electricity"

    else:
        return "Other"


def predict_priority(description):

    text = description.lower()

    urgent_words = [
        "accident", "dangerous", "emergency",
        "flood", "fire", "severe", "major"
    ]

    high_words = [
        "broken", "blocked", "leakage",
        "huge", "large", "overflow"
    ]

    if any(word in text for word in urgent_words):
        return "Critical"

    elif any(word in text for word in high_words):
        return "High"

    elif len(text) > 50:
        return "Medium"

    else:
        return "Low"
