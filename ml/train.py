from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
import joblib

def train_model(df):
    features = ["returns", "ma20", "ma50", "momentum", "rsi"]

    # 🎯 TARGET = FUTURE PRICE
    df["target"] = df["Close"].shift(-3)

    df = df.dropna()

    X = df[features]
    y = df["target"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestRegressor(n_estimators=100)
    model.fit(X_train, y_train)

    score = model.score(X_test, y_test)
    print("R² Score:", score)

    joblib.dump(model, "ml_model.pkl")

    return model