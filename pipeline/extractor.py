import pandas as pd
import requests
from pathlib import Path

class Extractor:
    def from_csv(self, path: str) -> pd.DataFrame:
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Input file not found: {path}")
        return pd.read_csv(p)

    def from_json(self, path: str) -> pd.DataFrame:
        return pd.read_json(path)

    def from_api(self, url: str, params: dict = {}) -> pd.DataFrame:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        data = response.json()
        # Handle nested API responses (e.g. Open-Meteo returns {"hourly": {...}})
        if "hourly" in data:
            return pd.DataFrame(data["hourly"])
        return pd.DataFrame(data)