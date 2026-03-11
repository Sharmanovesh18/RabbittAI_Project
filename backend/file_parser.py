"""
File Parser Module
Handles parsing CSV and Excel files into text format for AI analysis
"""

import pandas as pd
from typing import Tuple
from io import BytesIO


class FileParseError(Exception):
    """Raised when file parsing fails"""
    pass


def parse_upload_file(file_content: bytes, filename: str) -> Tuple[str, int]:
    """
    Parse CSV or Excel file and convert to structured text.
    
    Args:
        file_content: Raw file bytes
        filename: Name of the file
        
    Returns:
        Tuple of (parsed_text, row_count)
        
    Raises:
        FileParseError: If parsing fails
    """
    try:
        file_extension = filename.lower().split('.')[-1]
        
        if file_extension == 'csv':
            df = pd.read_csv(BytesIO(file_content))
        elif file_extension in ['xlsx', 'xls']:
            df = pd.read_excel(BytesIO(file_content))
        else:
            raise FileParseError(f"Unsupported file format: {file_extension}")
        
        if df.empty:
            raise FileParseError("Uploaded file is empty")
        
        # Convert DataFrame to formatted text
        parsed_text = _dataframe_to_text(df)
        
        return parsed_text, len(df)
    
    except Exception as e:
        if isinstance(e, FileParseError):
            raise
        raise FileParseError(f"Failed to parse file: {str(e)}")


def _dataframe_to_text(df: pd.DataFrame) -> str:
    """
    Convert a pandas DataFrame to formatted text representation.
    
    Args:
        df: pandas DataFrame
        
    Returns:
        Formatted text representation
    """
    lines = []
    
    # Add header row
    headers = [str(col) for col in df.columns]
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("|" + "|".join(["---"] * len(headers)) + "|")
    
    # Add data rows (limit to first 100 rows to avoid excessive text)
    max_rows = min(100, len(df))
    for idx, row in df.iloc[:max_rows].iterrows():
        values = [str(val) if pd.notna(val) else "N/A" for val in row]
        lines.append("| " + " | ".join(values) + " |")
    
    if len(df) > max_rows:
        lines.append(f"\n[... and {len(df) - max_rows} more rows]")
    
    # Add summary statistics
    lines.append("\n## Summary Statistics")
    lines.append(f"Total Rows: {len(df)}")
    lines.append(f"Total Columns: {len(df.columns)}")
    lines.append(f"Columns: {', '.join(headers)}")
    
    return "\n".join(lines)
