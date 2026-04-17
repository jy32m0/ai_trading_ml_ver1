# backtesting/backtest.py

from trading.simulator import buy_stock, sell_stock, portfolio, risk_management
from ml.predict import predict_signal
from ml.features import build_features

def reset():
    portfolio["cash"] = 10000
    portfolio["positions"] = {}

def backtest(df, ticker):
    reset()

    df = build_features(df)

    equity = []
    trades = []

    for i in range(50, len(df)):

        row = df.iloc[i]
        price = float(df["Close"].iloc[i])

        risk_management(ticker, price)

        decision = predict_signal(row)

        if decision["action"] == "BUY":
            size = int(decision["confidence"] / 20)
            buy_stock(ticker, price, size)
            trades.append(("BUY", ticker, price))

        elif decision["action"] == "SELL":
            sell_stock(ticker, price, 999)
            trades.append(("SELL", ticker, price))

        value = portfolio["cash"]

        if ticker in portfolio["positions"]:
            pos = portfolio["positions"][ticker]
            value += pos["shares"] * price

        equity.append(value)

    return equity, trades