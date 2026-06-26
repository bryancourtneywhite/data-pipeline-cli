# Data Pipeline CLI

A command-line ETL tool that ingests raw data from CSV files or REST APIs, validates and transforms it, and loads it into a SQLite or PostgreSQL database.

## What It Does

Takes messy source data and makes it usable — handling missing values, duplicate rows, inconsistent column names, and schema validation before anything touches the database. Fully configurable via YAML with no code changes needed to switch datasets or databases.

## Architecture

```
CLI (Typer)
    │
    ├── Extractor    → reads CSV, JSON, or HTTP API
    ├── Transformer  → normalizes columns, validates schema, cleans data
    └── Loader       → writes to database via SQLAlchemy (batched)
```

## Tech Stack

| Library | Purpose |
|---|---|
| Python 3.12+ | Core language |
| pandas | Data transformation and cleaning |
| SQLAlchemy | Database abstraction (SQLite + PostgreSQL) |
| Typer | CLI framework with auto-generated help |
| PyYAML | Config file parsing |
| pytest | Unit testing |

## Getting Started

```bash
git clone https://github.com/bryancourtneywhite/data-pipeline-cli
cd data-pipeline-cli
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
cp .env.example .env
```

## Usage

Run the pipeline with the default config:
```bash
python main.py
```

Override the source file:
```bash
python main.py --source data/my_file.csv
```

Use a different config file:
```bash
python main.py --config config/production.yaml
```

View all options:
```bash
python main.py --help
```

### Example Output

```
Loading config...
Extracting data...
  Extracted 11 rows
Transforming data...
  9 rows after cleaning
Loading into 'records'...
  Loaded 9 rows
Pipeline complete.
```

## Configuration

Edit `config/settings.yaml` to point the pipeline at your data source and database:

| Key | Description | Example |
|---|---|---|
| `database.url` | SQLAlchemy connection string | `sqlite:///pipeline.db` |
| `database.table_name` | Target table | `records` |
| `source.type` | `file` or `api` | `file` |
| `source.file_path` | Path to input CSV | `data/input.csv` |
| `source.api_url` | API endpoint (if type=api) | `https://api.example.com/data` |
| `pipeline.required_columns` | Columns that must exist | `["id", "timestamp", "value"]` |
| `pipeline.drop_duplicates` | Remove duplicate rows | `true` |
| `pipeline.batch_size` | Rows per DB write | `1000` |

## Running Tests

```bash
pytest tests/ -v
```

12 tests covering the Extractor, Transformer, and Loader modules.

## Key Design Decisions

- **`if_exists="append"`** in the loader — never replaces the table, always appends. Deduplication happens in the transformer so the pipeline is safe to re-run.
- **Normalize before validate** — column names are lowercased and stripped before schema validation, so source data with inconsistent casing doesn't cause false failures.
- **Config-driven** — switching from SQLite to PostgreSQL or pointing at a new dataset requires only a config change, not a code change.

## What I'd Do Differently

Add chunked reading with `pd.read_csv(chunksize=N)` from the start for large files, rather than loading everything into memory at once.
