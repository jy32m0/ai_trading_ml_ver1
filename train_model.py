import yfinance as yf
from ml.features import build_features
from ml.labels import create_labels
from ml.train import train_model
from config import TICKER

def run_training():
    df = yf.download(TICKER, period="1y", interval="1h")

    # Handle MultiIndex columns if present
    if isinstance(df.columns, type(df.columns)) and hasattr(df.columns, "levels"):
        df.columns = [col if isinstance(col, str) else col[0] for col in df.columns]

    df = build_features(df)
    df = create_labels(df)

    train_model(df)


if __name__ == "__main__":
    run_training()