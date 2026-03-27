import pandas as pd
from io import BytesIO

# Test the CSV data
csv_data = b"name,age\\nAlice,30\\nBob,25"
print("CSV data:", csv_data)
print("CSV data as string:", csv_data.decode('utf-8'))

# Try to read it
df = pd.read_csv(BytesIO(csv_data))
print("DataFrame:")
print(df)
print("Columns:", df.columns.tolist())
print("Shape:", df.shape)