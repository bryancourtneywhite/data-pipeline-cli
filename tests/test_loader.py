import pytest
import pandas as pd
from sqlalchemy import create_engine, text
from pipeline.loader import Loader


@pytest.fixture
def in_memory_loader():
    """Loader backed by an in-memory SQLite DB — no files created, cleaned up automatically."""
    return Loader(db_url="sqlite:///:memory:")


@pytest.fixture
def sample_df():
    return pd.DataFrame({
        "id": [1, 2, 3],
        "timestamp": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "value": [42.5, 38.1, 55.0],
    })


def test_load_returns_correct_row_count(in_memory_loader, sample_df):
    rows = in_memory_loader.load(sample_df, table_name="test_records")
    assert rows == 3


def test_load_writes_to_database(in_memory_loader, sample_df):
    in_memory_loader.load(sample_df, table_name="test_records")
    with in_memory_loader.engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM test_records"))
        count = result.scalar()
    assert count == 3


def test_load_appends_on_second_run(in_memory_loader, sample_df):
    in_memory_loader.load(sample_df, table_name="test_records")
    in_memory_loader.load(sample_df, table_name="test_records")
    with in_memory_loader.engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM test_records"))
        count = result.scalar()
    assert count == 6  # appended, not replaced
