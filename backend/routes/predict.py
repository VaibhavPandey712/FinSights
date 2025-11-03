import random

def predict_stock(company):
    prediction = random.choice(["up", "down"])
    confidence = round(random.uniform(0.6, 0.9), 2)
    return {
        "company": company,
        "prediction": prediction,
        "confidence": confidence
    }
