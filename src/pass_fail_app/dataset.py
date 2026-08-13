from pathlib import Path

import numpy as np
import pandas as pd

from .paths import DATA_FILE, PASS_MARK

NUM_STUDENTS = 2000


def generate_dataset(num_students: int = NUM_STUDENTS, pass_mark: int = PASS_MARK, overwrite: bool = False) -> pd.DataFrame:
    DATA_FILE.parent.mkdir(parents=True, exist_ok=True)

    if DATA_FILE.exists() and not overwrite:
        return pd.read_csv(DATA_FILE)

    np.random.seed(42)
    marks = np.random.normal(loc=55, scale=20, size=num_students)
    marks = np.clip(marks, 0, 100).round(1)
    student_ids = [f"S{i+1:04d}" for i in range(num_students)]
    results = np.where(marks >= pass_mark, "Pass", "Fail")

    df = pd.DataFrame({
        "StudentID": student_ids,
        "Marks": marks,
        "Result": results,
    })
    df.to_csv(DATA_FILE, index=False)
    return df


if __name__ == "__main__":
    df = generate_dataset()
    print(f"Dataset created: {DATA_FILE.name} ({len(df)} students)")
    print(df["Result"].value_counts())
    print(df.head())
