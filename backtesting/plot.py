import matplotlib.pyplot as plt

def plot_equity(equity):
    plt.plot(equity)
    plt.title("ML Strategy Equity Curve")
    plt.xlabel("Steps")
    plt.ylabel("Portfolio Value")
    plt.show()