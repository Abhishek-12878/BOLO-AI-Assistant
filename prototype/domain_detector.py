def detect_domain(text):
    text = text.lower()

    health = [
        "health","doctor","medicine","hospital",
        "स्वास्थ्य","दवा","डॉक्टर","बुखार","बीमारी",
        "पेट","सिरदर्द","खांसी","जुकाम","आहार"
    ]

    education = [
        "education","study","exam","college",
        "शिक्षा","पढ़ाई","परीक्षा","कॉलेज","स्कूल"
    ]

    weather = [
        "weather","rain","temperature","climate",
        "मौसम","बारिश","तापमान","धूप","ठंड"
    ]

    travel = [
        "travel","train","bus","flight",
        "यात्रा","ट्रेन","बस","फ्लाइट"
    ]

    for word in health:
        if word in text:
            return "Health"

    for word in education:
        if word in text:
            return "Education"

    for word in weather:
        if word in text:
            return "Weather"

    for word in travel:
        if word in text:
            return "Travel"

    return "General"