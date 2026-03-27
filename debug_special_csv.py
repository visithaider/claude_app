import pandas as pd
from io import BytesIO
import base64
from src.app.tools.csv_to_excel import csv_to_excel

# Test the CSV data with special characters
csv_data = b"name,description\nAlice,\"Hello, World!\"\nBob,\"Quote: \\\"test\\\"\""
print("CSV data:", csv_data)
print("CSV data as string:", csv_data.decode('utf-8'))

# Convert to Excel
excel_base64 = csv_to_excel(csv_data)
print("Excel base64 length:", len(excel_base64))

# Decode and verify it's a valid Excel file
excel_bytes = base64.b64decode(excel_base64)

# Read the Excel file with pandas
df = pd.read_excel(pd.io.common.BytesIO(excel_bytes))
print("DataFrame:")
print(df)
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)
print("Row 1 description:", repr(df.iloc[1]["description"]))