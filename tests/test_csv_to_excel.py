import base64
import os
import pandas as pd
import pytest
from src.app.tools.csv_to_excel import csv_to_excel


class TestCsvToExcel:
    def test_csv_to_excel_basic(self):
        """Test converting a simple CSV to Excel."""
        # Create sample CSV data
        csv_data = b"name,age\nAlice,30\nBob,25"

        # Convert to Excel
        excel_base64 = csv_to_excel(csv_data)

        # Verify it's a base64 string
        assert isinstance(excel_base64, str)
        assert len(excel_base64) > 0

        # Decode and verify it's a valid Excel file
        excel_bytes = base64.b64decode(excel_base64)

        # Read the Excel file with pandas
        df = pd.read_excel(pd.io.common.BytesIO(excel_bytes))

        # Verify the data
        assert len(df) == 2
        assert list(df.columns) == ["name", "age"]
        assert df.iloc[0]["name"] == "Alice"
        assert df.iloc[0]["age"] == 30
        assert df.iloc[1]["name"] == "Bob"
        assert df.iloc[1]["age"] == 25

    def test_csv_to_excel_empty(self):
        """Test converting an empty CSV to Excel."""
        # Create empty CSV data with just headers
        csv_data = b"name,age\n"

        # Convert to Excel
        excel_base64 = csv_to_excel(csv_data)

        # Verify it's a base64 string
        assert isinstance(excel_base64, str)
        assert len(excel_base64) > 0

        # Decode and verify it's a valid Excel file
        excel_bytes = base64.b64decode(excel_base64)

        # Read the Excel file with pandas
        df = pd.read_excel(pd.io.common.BytesIO(excel_bytes))

        # Verify the data
        assert len(df) == 0
        assert list(df.columns) == ["name", "age"]

    def test_csv_to_excel_with_special_characters(self):
        """Test converting CSV with special characters to Excel."""
        # Create CSV data with special characters
        # Proper CSV: fields with commas or quotes should be quoted
        # Inner quotes need to be escaped by doubling them ("" for ")
        csv_data = b'name,description\nAlice,"Hello, World!"\nBob,"Quote: ""test"""'

        # Convert to Excel
        excel_base64 = csv_to_excel(csv_data)

        # Verify it's a base64 string
        assert isinstance(excel_base64, str)
        assert len(excel_base64) > 0

        # Decode and verify it's a valid Excel file
        excel_bytes = base64.b64decode(excel_base64)

        # Read the Excel file with pandas
        df = pd.read_excel(pd.io.common.BytesIO(excel_bytes))

        # Verify the data
        assert len(df) == 2
        assert list(df.columns) == ["name", "description"]
        assert df.iloc[0]["name"] == "Alice"
        assert df.iloc[0]["description"] == "Hello, World!"
        assert df.iloc[1]["name"] == "Bob"
        assert df.iloc[1]["description"] == 'Quote: "test"'