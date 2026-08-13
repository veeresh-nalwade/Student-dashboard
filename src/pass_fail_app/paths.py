from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parent.parent
DATA_DIR = PROJECT_ROOT / "data"
WEB_DIR = PROJECT_ROOT / "web"

DATA_DIR.mkdir(parents=True, exist_ok=True)
WEB_DIR.mkdir(parents=True, exist_ok=True)

DATA_FILE = DATA_DIR / "student_data.csv"
MODEL_FILE = DATA_DIR / "pass_fail_model.pkl"
HISTORY_FILE = DATA_DIR / "session_history.csv"
PASS_MARK = 40
