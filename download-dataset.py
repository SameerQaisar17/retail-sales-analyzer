import kagglehub
import shutil
from pathlib import Path

print("Downloading Online Retail dataset...")

# Download dataset from Kaggle
path = kagglehub.dataset_download("vijayuv/onlineretail")

# Find downloaded Excel or CSV files
dataset_folder = Path(path)

files = list(dataset_folder.glob("*.xlsx"))
if not files:
    files = list(dataset_folder.glob("*.csv"))

if not files:
    raise FileNotFoundError("No Excel or CSV dataset found.")

# Copy the dataset into the project folder
source_file = files[0]

project_folder = Path(__file__).resolve().parent
destination = project_folder / "retail_sales.xlsx"

shutil.copy2(source_file, destination)

print("\nDataset downloaded successfully!")
print("Saved to:", destination)