"""Copy the project's fictional CSV datasets into a writable local folder.

This is SETUP ONLY; it does not implement any graded application features.
Running again will not overwrite previously saved password changes.
"""
from pathlib import Path
from shutil import copyfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "starter_data"
DESTINATION = ROOT / "working_data"
DESTINATION.mkdir(parents=True, exist_ok=True)

for name in ("School_Sample_Data_100_Students.csv", "School_Sample_Data_Credentials.csv"):
    target = DESTINATION / name
    if target.exists():
        print("Keeping existing file:", target.name)
    else:
        copyfile(SOURCE / name, target)
        print("Created working copy:", target.name)
