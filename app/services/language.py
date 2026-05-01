from langdetect import detect

def detect_language(text):
    try:
        lang = detect(text)
        if lang == "yo":
            return "yoruba"
        elif lang == "en":
            # crude pidgin detection
            if any(word in text.lower() for word in ["abi", "dey", "wetin"]):
                return "pidgin"
            return "english"
        return "english"
    except:
        return "english"


def translate_output(text, lang):

    if lang == "pidgin":
        return to_pidgin(text)

    if lang == "yoruba":
        return to_yoruba(text)

    return text


def to_pidgin(text):
    return ("I dey with you. No worry, you no dey alone. "
            "God still care about you. "
            "You fit talk to person wey go understand you.")


def to_yoruba(text):
    return ("Mo wa pelu re. O ko nikan. "
            "Olorun nife si e. "
            "Jowo ba eni kan soro fun iranlowo.")
