import random

def predict(match):
    return {
        "probability": round(random.uniform(0.45, 0.75), 3),
        "confidence": random.choice(["LOW","MEDIUM","HIGH"])
    }