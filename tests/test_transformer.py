import pytest
import pandas as pd
from pipeline.transformer import Transformer


@pytest.fixture
def transformer():
    return Transformer(required_columns=["id", "timestamp", "value"])


@pytest.fixture
def clean_df():
    return pd.DataFrame({
        "id": [1, 2, 3],
        "timestamp": ["2024-01-01", "2024-01-02", "2024-01-03"],
        "value": [42.5, 38.1, 55.0],
    })


def test_valid_schema_passes(transformer, clean_df):
    result = transformer.validate_schema(clean_df)
    assert list(result.columns) == ["id", "timestamp", "value"]


def test_missing_required_column_raises_error(transformer):
    df = pd.DataFrame({"id": [1], "timestamp": ["2024-01-01"]})  # missing 'value'
    with pytest.raises(ValueError) as exc_info:
        transformer.validate_schema(df)
    assert "value" in str(exc_info.value)


def test_duplicates_are_removed(transformer):
    df = pd.DataFrame({
        "id": [1, 1],
        "timestamp": ["2024-01-01", "2024-01-01"],
        "value": [42.5, 42.5],
    })
    result = transformer.run(df)
    assert len(result) == 1


def test_rows_with_missing_required_values_dropped(transformer):
    df = pd.DataFrame({
        "id": [1, 2],
        "timestamp": ["2024-01-01", "2024-01-02"],
        "value": [42.5, None],   # row 2 missing value
    })
    result = transformer.run(df)
    assert len(result) == 1


def test_column_names_normalized(transformer):
    df = pd.DataFrame({
        "ID": [1],
        "Time Stamp": ["2024-01-01"],
        "Value": [42.5],
    })
    # Use a transformer that matches the normalized column names
    t = Transformer(required_columns=["id", "time_stamp", "value"])
    result = t.run(df)
    assert "id" in result.columns
    assert "time_stamp" in result.columns
    assert "value" in result.columns
