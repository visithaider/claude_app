import pandas as pd
import base64
from io import BytesIO
from pydantic import Field


def csv_to_excel(
    csv_data: bytes = Field(description="CSV file content as bytes"),
) -> str:
    """Converts CSV data to an Excel file.

    Args:
        csv_data: The CSV file content as bytes.

    Returns:
        A base64 encoded string of the Excel file.

    Example:
        >>> csv_data = b"name,age\\nAlice,30\\nBob,25"
        >>> excel_base64 = csv_to_excel(csv_data)
        >>> # The client can then decode the base64 string to get the Excel file.
    """
    # Read the CSV data
    df = pd.read_csv(BytesIO(csv_data))

    # Write to Excel in memory
    output = BytesIO()
    df.to_excel(output, index=False)
    excel_data = output.getvalue()

    # Encode to base64
    base64_excel = base64.b64encode(excel_data).decode('utf-8')

    return base64_excel