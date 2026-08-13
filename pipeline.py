"""
pipeline.py
-----------
Runs the complete project preparation pipeline:
  1) generate_dataset.py
  2) train_model.py

Usage:
    python pipeline.py
"""

import os
import subprocess
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

print("Running pipeline: generate dataset and train model...")
subprocess.check_call([sys.executable, os.path.join(BASE_DIR, "generate_dataset.py")])
subprocess.check_call([sys.executable, os.path.join(BASE_DIR, "train_model.py")])
print("Pipeline complete. You can now run: python app.py")
