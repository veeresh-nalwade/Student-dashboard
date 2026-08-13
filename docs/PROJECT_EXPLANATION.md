# Student Pass/Fail Analysis — Project Explanation

This document explains the project structure, the purpose of each file, key functions/classes, data flow, and how to run and extend the project. It is intended to be converted to PDF for sharing.

---

## Overview

A small project that builds a synthetic student marks dataset, trains a Logistic Regression model to predict Pass/Fail, and provides two UIs:
- A desktop Tkinter application (`src/pass_fail_app/app.py`) with charts and an entry form.
- A static web dashboard (`login.html` and `dashboard.html`) that runs client-side in the browser.

Data and model artifacts are stored under the `data/` folder (see `src/pass_fail_app/paths.py`).

Core pipeline steps (top-level):
1. `generate_dataset.py` — creates `student_data.csv` of synthetic marks.
2. `train_model.py` — trains and saves `pass_fail_model.pkl`.
3. `app.py` / `src/pass_fail_app/app.py` — launch the GUI.

---

## How to run (quick)

From the `pass_fail_app` folder run:

```bash
python generate_dataset.py   # create student_data.csv
python train_model.py        # train model and save pass_fail_model.pkl
python app.py                # launch the GUI (desktop)
```

Or run the helper pipeline:

```bash
python pipeline.py
python app.py
```

To open the web UI, open [login.html](login.html) in a browser.

---

## File-by-file explanation

- [generate_dataset.py](generate_dataset.py)
  - Purpose: Create a synthetic dataset (default 2000 rows) of student IDs, `Marks`, and `Result` (`Pass`/`Fail`).
  - Key constants: `NUM_STUDENTS = 2000`, `PASS_MARK = 40`.
  - Method: Draw marks from a clipped normal distribution (mean 55, sd 20), round to one decimal, assign `Pass` when marks >= pass mark, and save to `student_data.csv`.

- [train_model.py](train_model.py)
  - Purpose: Train a `LogisticRegression` classifier using `Marks` to predict `Result`.
  - Flow:
    1. If `student_data.csv` missing, it calls `generate_dataset.py`.
    2. Loads dataset using `pandas`.
    3. Splits into train/test (stratified, 20% test).
    4. Trains `LogisticRegression(random_state=42)` and evaluates accuracy.
    5. Saves model using `joblib.dump()` as `pass_fail_model.pkl`.
  - Outputs: printed classification report and saved model file.

- [pipeline.py](pipeline.py)
  - Purpose: Convenience script that runs `generate_dataset.py` then `train_model.py`.
  - Implementation: Uses `subprocess.check_call` with the current Python interpreter.

- [app.py](app.py) (top-level)
  - Purpose: Desktop launcher that opens `login.html` or `dashboard.html` in the default web browser. This is a small helper for the web dashboard.

- [README.md](README.md)
  - Purpose: Usage instructions, troubleshooting tips, and short descriptions of files.

- [requirements.txt](requirements.txt)
  - Lists runtime dependencies: `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn`, `joblib`.


### Package: `src/pass_fail_app`

- [paths.py](src/pass_fail_app/paths.py)
  - Exposes project-local paths using `pathlib.Path`:
    - `PACKAGE_DIR` — package folder
    - `PROJECT_ROOT` — project root
    - `DATA_DIR`, `WEB_DIR` — data and web folders (created if missing)
    - `DATA_FILE`, `MODEL_FILE`, `HISTORY_FILE`, `PASS_MARK` constants used across the package

- [dataset.py](src/pass_fail_app/dataset.py)
  - Function: `generate_dataset(num_students=2000, pass_mark=40, overwrite=False)`
  - Behavior: If dataset exists and `overwrite` is `False`, returns existing CSV; otherwise generates synthetic marks and saves to `DATA_FILE`.
  - Returns: `pandas.DataFrame` of the dataset.

- [train.py](src/pass_fail_app/train.py)
  - Function: `train_model(overwrite=False)`
  - Behavior: Ensures dataset exists, trains `LogisticRegression` on `Marks`, prints evaluation, saves model to `MODEL_FILE`, and returns trained model object.

- [app.py](src/pass_fail_app/app.py)
  - A Tkinter application class `PassFailApp` with the following features:
    - Left panel: form to enter `Name` and `Marks` with `Predict`, `Clear`, `Clear History` buttons.
    - Right panel: notebook tabs with three charts:
      1. Dataset Pass/Fail split (pie chart)
      2. Marks distribution (histogram with pass mark vertical line)
      3. User entries pass/fail split (bar chart updated live)
    - Prediction: calls `model.predict` and `model.predict_proba` to display Pass/Fail and confidence, appends the entry to `session_history.csv` and refreshes charts.
  - Helper functions:
    - `_load_dataset()`, `_load_model()`, `_load_history()` — load required artifacts and raise helpful errors if missing.
    - `_draw_dataset_charts()` and `_draw_history_chart()` — render matplotlib/seaborn figures and embed them with `FigureCanvasTkAgg`.

- [__main__.py](src/pass_fail_app/__main__.py)
  - Allows running the package as `python -m pass_fail_app` to start the GUI.

---

## Data flow and key interactions

1. `generate_dataset.py` (or `src.pass_fail_app.dataset.generate_dataset`) creates `DATA_FILE`.
2. `train_model.py` (or `src.pass_fail_app.train.train_model`) loads `DATA_FILE`, trains a `LogisticRegression` model using the `Marks` column and saves `MODEL_FILE`.
3. `src/pass_fail_app/app.py` loads `DATA_FILE` and `MODEL_FILE` at start. User interactions call the model for instant predictions; user entries are appended to `HISTORY_FILE`.
4. `login.html` / `dashboard.html` provide a browser-based demo alternative that reads a sample CSV or accepts file imports client-side.

---

## Extending the project

- Add more features (multiple subjects): expand dataset schema to include subject columns, change training features (averages or per-subject columns).
- Improve model: add more features (attendance, assignment scores), try different classifiers, tune hyperparameters, or use cross-validation.
- Add persistent backend: convert the web dashboard to a Flask/FastAPI app to host the model and data, enabling multi-user storage.
- Secure login: replace the demo front-end gate with a real authentication flow.

---

## Troubleshooting notes

- If the GUI complains about missing files, ensure you ran `generate_dataset.py` and `train_model.py` from the `pass_fail_app` folder (or run `pipeline.py`).
- On Linux, install `python3-tk` if Tkinter GUI fails to start.

---

## Convert this Markdown to PDF

Option A — using `pandoc` (recommended if installed):

```bash
# install pandoc (system) if needed, then:
pandoc docs/PROJECT_EXPLANATION.md -s -o docs/PROJECT_EXPLANATION.pdf
```

Option B — using your editor/browser: open `docs/PROJECT_EXPLANATION.md` in VS Code or a Markdown viewer and print to PDF.

Option C — using Python (example with `markdown` + `weasyprint`):

```bash
pip install markdown weasyprint
python - <<'PY'
import markdown
from weasyprint import HTML
md = open('docs/PROJECT_EXPLANATION.md').read()
html = markdown.markdown(md)
HTML(string=html).write_pdf('docs/PROJECT_EXPLANATION.pdf')
PY
```

---

## Files referenced in this explanation

- [generate_dataset.py](generate_dataset.py)
- [train_model.py](train_model.py)
- [pipeline.py](pipeline.py)
- [app.py](app.py)
- [README.md](README.md)
- [login.html](login.html)
- [dashboard.html](dashboard.html)
- [src/pass_fail_app/app.py](src/pass_fail_app/app.py)
- [src/pass_fail_app/dataset.py](src/pass_fail_app/dataset.py)
- [src/pass_fail_app/train.py](src/pass_fail_app/train.py)
- [src/pass_fail_app/paths.py](src/pass_fail_app/paths.py)

---

If you'd like, I can convert this Markdown to PDF here — I will need your permission to install `weasyprint`/`markdown` or `pandoc` if they aren't available. Alternatively I can produce a PDF using a simpler pure-Python approach; tell me which you prefer.
