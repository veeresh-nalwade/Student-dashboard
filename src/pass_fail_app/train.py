from pathlib import Path

import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split

from .dataset import generate_dataset
from .paths import DATA_FILE, MODEL_FILE


def train_model(overwrite: bool = False) -> LogisticRegression:
    if not DATA_FILE.exists():
        generate_dataset(overwrite=overwrite)

    df = pd.read_csv(DATA_FILE)
    X = df[["Marks"]]
    y = df["Result"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(random_state=42, solver="lbfgs", max_iter=1000)
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    acc = accuracy_score(y_test, y_pred)
    print(f"Model trained. Test accuracy: {acc*100:.2f}%")
    print(classification_report(y_test, y_pred))

    MODEL_FILE.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, MODEL_FILE)
    print(f"Model saved as {MODEL_FILE.name}")
    return model


if __name__ == "__main__":
    train_model()
