import joblib
import pandas as pd

model = joblib.load("ml_model.pkl")

FEATURES = ["returns", "ma20", "ma50", "momentum", "rsi"]

def predict_future_prices(df, steps=3):
    df = df.copy()

    predictions = []

    for step in range(1, steps + 1):
        row = df.iloc[-1].copy()

        X = row[FEATURES].values.reshape(1, -1)

        predicted_price = model.predict(X)[0]

        future_date = df.index[-1] + pd.Timedelta(hours=step)

        predictions.append({
            "date": future_date,
            "predicted_price": float(predicted_price)
        })

    return predictions