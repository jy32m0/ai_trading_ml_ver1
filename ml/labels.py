def create_labels(df, horizon=5):
    df = df.copy()

    df["future_return"] = df["Close"].shift(-horizon) / df["Close"] - 1

    df["label"] = 0

    df.loc[df["future_return"] > 0.01, "label"] = 1
    df.loc[df["future_return"] < -0.01, "label"] = -1

    # Following causes ValueError: The truth value of a Series is ambiguous. Use a.empty, a.bool(), a.item(), a.any() or a.all().
    # with df["label"] = df.apply(label, axis=1) 
    # because row["future_return"] is sometimes not a scalar, but a Series/NaN/object.
    # The new code above is faster, no ambiguity errors and cleaner logic.

        # df = df.copy()

        # df["future_return"] = df["Close"].shift(-horizon) / df["Close"] - 1

        # def label(row):
        #     if row["future_return"] > 0.01:
        #         return 1
        #     elif row["future_return"] < -0.01:
        #         return -1
        #     return 0

        # df["label"] = df.apply(label, axis=1)
    ################################################################################

    return df.dropna()