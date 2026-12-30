
from pathlib import Path
import os

# --------------------------------------------------
# 1. WORKSPACE PROJECT LOCATION
# --------------------------------------------------

WORKSPACE_FOLDER = Path(
    "/Workspace/Users/inceptezlabs@gmail.com/deai-2026/projects/ingestion_ai_framework"
)

# --------------------------------------------------
# 2. UNITY CATALOG VOLUME LOCATION
# --------------------------------------------------

VOLUME_FOLDER = (
    "/Volumes/catalog1_dropme/schema1_dropme/volume1_dropme/ai_profiler1"
)

# --------------------------------------------------
# 3. CREATE WORKSPACE FOLDER
# --------------------------------------------------

WORKSPACE_FOLDER.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# 4. CREATE PYTHON SCRIPT IN WORKSPACE
# --------------------------------------------------

script_file = WORKSPACE_FOLDER / "data_profiler.py"

if not script_file.exists():
    script_file.write_text(
        'print("Data Profiler application started")\n',
        encoding="utf-8"
    )

# --------------------------------------------------
# 5. CREATE REQUIREMENTS.TXT IN WORKSPACE
# --------------------------------------------------

requirements_file = WORKSPACE_FOLDER / "requirements.txt"

if not requirements_file.exists():
    requirements_file.write_text(
        "pandas\n"
        "openpyxl\n"
        "python-dotenv\n"
        "google-genai\n"
        "requests\n",
        encoding="utf-8"
    )

# --------------------------------------------------
# 6. CREATE .ENV IN WORKSPACE
# --------------------------------------------------

env_file = WORKSPACE_FOLDER / ".env"

if not env_file.exists():
    env_file.write_text(
        "GEMINI_API_KEY=PASTE_YOUR_GEMINI_API_KEY_HERE\n",
        encoding="utf-8"
    )

# --------------------------------------------------
# 7. CREATE ONLY DATA FOLDERS IN VOLUME
# --------------------------------------------------

folders = [
    "landing",
    "data/processing",
    "data/archive",
    "data/error",
    "data/output"
]

print("\nCREATING VOLUME DATA FOLDERS")

for folder in folders:

    folder_path = f"{VOLUME_FOLDER}/{folder}"

    try:
        dbutils.fs.mkdirs(folder_path)

        # Verify folder creation
        dbutils.fs.ls(folder_path)

        print("[CREATED / VERIFIED]", folder_path)

    except Exception as e:
        print("[ERROR]", folder_path)
        print("Reason:", str(e))

# --------------------------------------------------
# 8. DISPLAY WORKSPACE FILES
# --------------------------------------------------

print("\nWORKSPACE FILES")

for path in sorted(WORKSPACE_FOLDER.iterdir()):
    print("[DIR]" if path.is_dir() else "[FILE]", path)

# --------------------------------------------------
# 9. DISPLAY VOLUME DATA FOLDERS
# --------------------------------------------------

print("\nVOLUME DATA FOLDERS")

for folder in folders:

    folder_path = f"{VOLUME_FOLDER}/{folder}"

    try:
        dbutils.fs.ls(folder_path)
        print("[AVAILABLE]", folder_path)

    except Exception as e:
        print("[NOT AVAILABLE]", folder_path, str(e))

print("\nPROJECT SETUP COMPLETED")
