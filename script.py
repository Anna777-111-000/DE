import pandas as pd

file_excel = "Import.xlsx"

for sheet_name, df in pd.read_excel(file_excel, sheet_name=None).items():
    df.to_csv(f"{sheet_name}.csv", index=False, encoding="utf-8-sig")