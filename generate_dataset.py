"""
generate_dataset.py
--------------------
Creates a synthetic dataset of 2000 students with marks (out of 100)
and a Pass/Fail label, and saves it as student_data.csv.

Pass rule: Marks >= 40  -> Pass
           Marks <  40  -> Fail

Run once before training the model:
    python generate_dataset.py
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NUM_STUDENTS = 2000
PASS_MARK = 40

# Generate realistic-looking marks (0-100) using a normal distribution
# centered around 55, clipped to valid range.
marks = np.random.normal(loc=55, scale=20, size=NUM_STUDENTS)
marks = np.clip(marks, 0, 100).round(1)

student_ids = [f"S{i+1:04d}" for i in range(NUM_STUDENTS)]
results = np.where(marks >= PASS_MARK, "Pass", "Fail")

df = pd.DataFrame({
    "StudentID": student_ids,
    "Marks": marks,
    "Result": results
})

df.to_csv(os.path.join(BASE_DIR, "student_data.csv"), index=False)

print(f"Dataset created: student_data.csv ({NUM_STUDENTS} students)")
print(df["Result"].value_counts())
print(df.head())
