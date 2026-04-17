from config import TICKER
from train_model import run_training
from run_backtest import run_backtest


def main():
    print(f"Running training and backtest for {TICKER}...")
    run_training()
    run_backtest()


if __name__ == "__main__":
    main()
