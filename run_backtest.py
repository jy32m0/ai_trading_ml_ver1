import yfinance as yf
from backtesting.backtest import backtest
from backtesting.metrics import total_return, max_drawdown, win_rate
from backtesting.plot import plot_equity
from config import TICKER

def run_backtest():
    df = yf.download(TICKER, period="6mo", interval="1h")

    # Handle MultiIndex columns if present
    if isinstance(df.columns, type(df.columns)) and hasattr(df.columns, "levels"):
        df.columns = [col if isinstance(col, str) else col[0] for col in df.columns]

    equity, trades = backtest(df, TICKER)

    print("Final Equity:", equity[-1])
    print("Total Return:", total_return(equity))
    print("Max Drawdown:", max_drawdown(equity))
    print("Win Rate:", win_rate(trades))

    plot_equity(equity)


if __name__ == "__main__":
    run_backtest()