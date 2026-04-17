from numpy.ma import size


portfolio = {
    "cash": 10000,
    "positions": {}
}

STOP_LOSS = 0.95
TAKE_PROFIT = 1.10

def buy_stock(ticker, price, size):
    price = float(price)
    size = int(size)
    cost = float(price * size)

    # print(type(price), price)
    # print(type(portfolio["cash"]), portfolio["cash"])

    if float(portfolio["cash"]) < cost:
        return

    if ticker not in portfolio["positions"]:
        portfolio["positions"][ticker] = {
            "shares": 0,
            "avg_price": 0
        }

    pos = portfolio["positions"][ticker]

    total_cost = pos["avg_price"] * pos["shares"] + cost
    total_shares = pos["shares"] + size

    pos["shares"] = total_shares
    pos["avg_price"] = total_cost / total_shares

    portfolio["cash"] -= cost


def sell_stock(ticker, price, size):
    if ticker not in portfolio["positions"]:
        return

    pos = portfolio["positions"][ticker]
    sell_size = min(size, pos["shares"])

    portfolio["cash"] += float(sell_size * price)
    pos["shares"] -= sell_size

    if pos["shares"] == 0:
        del portfolio["positions"][ticker]


def risk_management(ticker, price):
    pos = portfolio["positions"].get(ticker)
    if not pos:
        return

    entry = pos["avg_price"]

    if price <= entry * STOP_LOSS:
        sell_stock(ticker, price, pos["shares"])

    elif price >= entry * TAKE_PROFIT:
        sell_stock(ticker, price, pos["shares"])