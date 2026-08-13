"""
train_model.py
---------------
Trains a Logistic Regression classifier on student_data.csv to predict
Pass/Fail from Marks, and saves the trained model as pass_fail_model.pkl.

Run once after generating the dataset:
    python train_model.py
"""

import os
import subprocess
import sys
import pandas as pd
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(BASE_DIR, "student_data.csv")

# 1. Ensure dataset exists
if not os.path.exists(DATA_FILE):
    print("student_data.csv not found. Generating dataset first...")
    subprocess.check_call([sys.executable, os.path.join(BASE_DIR, "generate_dataset.py")])

# 2. Load dataset
df = pd.read_csv(DATA_FILE)

X = df[["Marks"]]
y = df["Result"]

# 2. Train/test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Train model
model = LogisticRegression(random_state=42, solver="lbfgs", max_iter=1000)
model.fit(X_train, y_train)

# 4. Evaluate
y_pred = model.predict(X_test)
acc = accuracy_score(y_test, y_pred)

print(f"Model trained. Test accuracy: {acc*100:.2f}%")
print(classification_report(y_test, y_pred))

# 5. Save model
joblib.dump(model, os.path.join(BASE_DIR, "pass_fail_model.pkl"))
print("Model saved as pass_fail_model.pkl")
