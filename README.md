# Student Pass/Fail Analysis (Tkinter Desktop App)

A desktop GUI application that predicts whether a student passes or fails
based on marks, using a model trained on a synthetic dataset of 2000
students (marks out of 100). Built with **Tkinter** for the UI and
**matplotlib/seaborn** for visualizations.

## What it does
- Lets you type in a student's **name** and **marks (0-100)**
- Predicts **Pass / Fail** using a Logistic Regression model trained on
  2,000 students, and shows the result as a big clear colored banner
  (green = Pass, red = Fail) with the model's confidence %
- Keeps a running **history** of everyone you've entered (saved to
  `session_history.csv`, so it's still there next time you open the app)
- Three live charts (matplotlib/seaborn), shown as tabs:
  1. **Dataset: Pass/Fail Split** — pie chart of the 2000-student dataset
  2. **Dataset: Marks Distribution** — histogram of marks, colored by result,
     with a dashed line at the pass mark (40)
  3. **Your Entries: Pass/Fail Split** — bar chart that updates as you add
     more students

## Setup

1. Install Python 3.9+ (Tkinter ships with standard Python on Windows/Mac;
   on Linux you may need `sudo apt install python3-tk`).
2. Install the required packages:
   ```
   pip install -r requirements.txt
   ```

## How to run

Run these three commands **in order**, from inside this folder:

```bash
python generate_dataset.py   # Step 1: creates student_data.csv (2000 students)
python train_model.py        # Step 2: trains the model, creates pass_fail_model.pkl
python app.py                # Step 3: launches the GUI
```

Or run the new helper pipeline script to generate the dataset and train the model automatically:

```bash
python pipeline.py
python app.py
```

You only need to re-run steps 1 and 2 once (unless you want to regenerate
the dataset or retrain). After that, just run `python app.py` to open the app.

### Troubleshooting (Windows / VS Code terminal)

- **"Missing files" error even though the files are there** — you're running
  the script from a folder *above* `pass_fail_app` (e.g. `Project1>` instead
  of `Project1\pass_fail_app>`). Either `cd` into the `pass_fail_app` folder
  first, or use the newer version of these scripts here, which now find
  their files by their own folder no matter where you run them from.
- **`app.py : The term 'app.py' is not recognized...`** — PowerShell needs
  the `python` command in front of the filename. Use `python app.py`, not
  just `app.py`.
- Quick way to be sure you're in the right place:
  ```powershell
  cd path\to\pass_fail_app
  python generate_dataset.py
  python train_model.py
  python app.py
  ```

## Files
| File                  | Purpose                                              |
|------------------------|------------------------------------------------------|
| `generate_dataset.py`  | Creates `student_data.csv` — 2000 synthetic students |
| `train_model.py`       | Trains & saves `pass_fail_model.pkl`                  |
| `app.py`               | Opens the browser dashboard (login.html -> dashboard.html) |
| `student_data.csv`     | Generated dataset (created by step 1)                 |
| `pass_fail_model.pkl`  | Trained model (created by step 2)                     |
| `session_history.csv`  | Your entered students (created automatically by app)  |

## Web Dashboard (login.html + dashboard.html)

A separate, self-contained web dashboard is also included — no Python or
server needed, just open it in a browser.

- **`login.html`** — start here. Demo credentials: **admin** / **admin123**
  (this is a front-end-only demo gate with no real backend — swap in real
  authentication before deploying anywhere public).
- **`dashboard.html`** — the dashboard itself, opened automatically after
  sign-in. Includes:
  - A "Call a Student" panel — enter a name + marks, get an instant
    PASS/FAIL stamp
  - An **Import Your Own Dataset** card — upload any CSV with a `Marks`
    column (a `Name` column is optional) and every KPI + chart updates
    instantly to reflect your file. Click "Reset to sample data" to go
    back to the built-in 2,000-student dataset. Try it with the included
    `sample_import.csv` (50 students).
  - 3 charts (Chart.js): Pass/Fail donut, grade-band bar chart, and a
    pass-rate-by-batch line chart
  - KPI cards with small icons, and a header/login mark icon

To use: unzip the folder and open `login.html` directly in any browser
(Chrome, Edge, Firefox, Safari) — double-click the file, no installation
required.

## Customizing
- **Pass mark**: change `PASS_MARK = 40` in `generate_dataset.py` and
  `app.py` (keep both in sync), then regenerate the dataset and retrain.
- **Dataset size**: change `NUM_STUDENTS = 2000` in `generate_dataset.py`.
- **Multiple subjects / average marks**: currently the app uses a single
  total marks value (out of 100). It can be extended to take several
  subject marks and average them — ask if you'd like that version.
