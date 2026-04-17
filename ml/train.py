from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

def train_model(df):
    features = ["returns", "ma20", "ma50", "momentum", "rsi"]

    X = df[features]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, shuffle=False
    )

    model = RandomForestClassifier(n_estimators=100)
    model.fit(X_train, y_train)

    print("Accuracy:", model.score(X_test, y_test))

    joblib.dump(model, "ml_model.pkl")

    return model