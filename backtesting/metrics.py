def total_return(equity):
    return (equity[-1] / equity[0]) - 1 if len(equity) > 1 else 0


def max_drawdown(equity):
    peak = equity[0]
    max_dd = 0

    for val in equity:
        if val > peak:
            peak = val

        dd = (peak - val) / peak
        if dd > max_dd:
            max_dd = dd

    return max_dd


def win_rate(trades):
    wins = 0
    total = 0

    for i in range(1, len(trades)):
        prev = trades[i-1]
        curr = trades[i]

        if prev[0] == "BUY" and curr[0] == "SELL":
            total += 1
            if curr[2] > prev[2]:
                wins += 1

    return wins / total if total > 0 else 0