import pandas as pd
from typing import List


class Transformer:
    def __init__(self, required_columns: List[str], drop_duplicates: bool = True):
        self.required_columns = required_columns
        self.drop_duplicates = drop_duplicates

    def normalize_columns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Normalize column names: strip whitespace, lowercase, replace spaces with underscores."""
        df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]
        return df

    def validate_schema(self, df: pd.DataFrame) -> pd.DataFrame:
        """Check that all required columns exist after normalization."""
        missing = [c for c in self.required_columns if c not in df.columns]
        if missing:
            raise ValueError(f"Missing required columns: {missing}")
        return df

    def clean(self, df: pd.DataFrame) -> pd.DataFrame:
        """Drop rows with missing required values and remove duplicates."""
        df = df.dropna(subset=self.required_columns)
        if self.drop_duplicates:
            df = df.drop_duplicates()
        return df

    def run(self, df: pd.DataFrame) -> pd.DataFrame:
        df = self.normalize_columns(df)  # 1. normalize names
        df = self.validate_schema(df)    # 2. validate against normalized names
        df = self.clean(df)              # 3. drop nulls and duplicates
        return df
