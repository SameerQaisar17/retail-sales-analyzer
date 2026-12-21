import pandas as pd
from pathlib import Path

file_path = Path(__file__).parent / "retail_sales.xlsx"

df = pd.read_excel(file_path)

print("\n📊 DATASET INFORMATION")
print("=" * 45)

print("\nDataset shape:")
print(df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())

print("\nData types:")
print(df.dtypes)