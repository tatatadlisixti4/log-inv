from pathlib import Path
import pandas as pd
import os

BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR  = os.path.join(BASE_DIR, "data", "output")

def df_upper_column(df: pd.DataFrame):
	df.columns = df.columns.str.upper()
	return df

def df_to_xlsx(df: pd.DataFrame, nombre: str):
	url = os.path.join(OUTPUT_DIR, f"{nombre}.xlsx")
	#df = df_upper_column(df)
	df.to_excel(url, index=False)