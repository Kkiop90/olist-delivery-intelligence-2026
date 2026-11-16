import pandas as pd  
from pathlib import Path

# Find the main project folder
BASE_DIR = Path(__file__).resolve().parent.parent

# Locate the raw data folder
DATA_PATH = BASE_DIR / "data" / "raw"


# Create a reusable function
def load_data(filename):
    file_path = DATA_PATH / filename

    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    return pd.read_csv(file_path)