import pytest
import pandas as pd
from pathlib import Path
from pipeline.extractor import Extractor


@pytest.fixture
def extractor():
    return Extractor()


@pytest.fixture
def sample_csv(tmp_path):
    """Create a temporary CSV file for testing."""
    csv_content = "id,timestamp,value\n1,2024-01-01,42.5\n2,2024-01-02,38.1\n"
    csv_file = tmp_path / "test.csv"
    csv_file.write_text(csv_content)
    return str(csv_file)


def test_from_csv_returns_dataframe(extractor, sample_csv):
    df = extractor.from_csv(sample_csv)
    assert isinstance(df, pd.DataFrame)


def test_from_csv_correct_row_count(extractor, sample_csv):
    df = extractor.from_csv(sample_csv)
    assert len(df) == 2


def test_from_csv_correct_columns(extractor, sample_csv):
    df = extractor.from_csv(sample_csv)
    assert list(df.columns) == ["id", "timestamp", "value"]


def test_from_csv_missing_file_raises_error(extractor):
    with pytest.raises(FileNotFoundError):
        extractor.from_csv("nonexistent/path/file.csv")
