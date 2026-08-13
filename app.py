"""
app.py
------
Student Pass/Fail Analysis Web Dashboard Launcher

Run:
    python app.py                # opens the browser dashboard

This launcher opens the browser-based dashboard starting from
`login.html` and `dashboard.html`.
"""

import sys
import webbrowser
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    candidates = [
        root / "login.html",
        root / "dashboard.html",
        root / "web" / "login.html",
        root / "web" / "dashboard.html",
    ]
    dashboard_file = next((path for path in candidates if path.exists()), None)

    if dashboard_file is None:
        print(
            "Dashboard file not found. Ensure login.html or dashboard.html exists in the project root or web/ folder.",
            file=sys.stderr,
        )
        sys.exit(1)

    url = dashboard_file.as_uri()
    print(f"Opening dashboard in your browser: {url}")
    webbrowser.open(url)


if __name__ == "__main__":
    main()
