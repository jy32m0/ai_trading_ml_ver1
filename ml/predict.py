import joblib

model = joblib.load("ml_model.pkl")

FEATURES = ["returns", "ma20", "ma50", "momentum", "rsi"]

def predict_signal(row):
    #X = row[FEATURES].values.reshape(1, -1)
    X = row[FEATURES].to_frame().T

    pred = model.predict(X)[0]
    prob = max(model.predict_proba(X)[0])

    if prob < 0.6:
        return {"action": "HOLD", "confidence": int(prob * 100)}

    if pred == 1:
        return {"action": "BUY", "confidence": int(prob * 100)}
    elif pred == -1:
        return {"action": "SELL", "confidence": int(prob * 100)}

    return {"action": "HOLD", "confidence": int(prob * 100)}