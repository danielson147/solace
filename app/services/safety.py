HIGH_RISK = [
    "suicide", "kill myself", "end my life",
    "i want to die", "no reason to live"
]

HANDOVER_TRIGGERS = [
    "talk to someone", "human", "real person",
    "pastor", "counsellor", "help me"
]

def is_high_risk(msg):
    msg = msg.lower()
    return any(word in msg for word in HIGH_RISK)

def wants_human(msg):
    msg = msg.lower()
    return any(word in msg for word in HANDOVER_TRIGGERS)
