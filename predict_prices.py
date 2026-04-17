import yfinance as yf
from ml.features import build_features
from ml.predict_prices import predict_future_prices

ticker = "AAPL"

df = yf.download(ticker, period="30d", interval="1h")

# FIX MULTIINDEX
df.columns = [col if isinstance(col, str) else col[0] for col in df.columns]

df = build_features(df)

predictions = predict_future_prices(df, steps=3)

print("\n📊 Future Price Predictions:\n")

for p in predictions:
    print(f"{p['date']} → ${p['predicted_price']:.2f}")