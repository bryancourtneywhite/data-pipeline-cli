import typer
import yaml
from pipeline.extractor import Extractor
from pipeline.transformer import Transformer
from pipeline.loader import Loader

app = typer.Typer(help="Data Pipeline CLI — ingest, transform, and load data into a database.")


def load_config(path: str = "config/settings.yaml") -> dict:
    with open(path) as f:
        return yaml.safe_load(f)


@app.command()
def run(
    source: str = typer.Option(None, help="Override source file path from config"),
    config: str = typer.Option("config/settings.yaml", help="Path to config file"),
):
    """Run the full ETL pipeline: extract, transform, and load."""

    typer.echo("Loading config...")
    cfg = load_config(config)

    src_cfg = cfg["source"]
    db_cfg = cfg["database"]
    pipe_cfg = cfg["pipeline"]

    extractor = Extractor()
    transformer = Transformer(
        required_columns=pipe_cfg["required_columns"],
        drop_duplicates=pipe_cfg["drop_duplicates"],
    )
    loader = Loader(db_url=db_cfg["url"])

    # Extract
    typer.echo("Extracting data...")
    file_path = source or src_cfg["file_path"]

    if src_cfg["type"] == "api":
        df = extractor.from_api(src_cfg["api_url"], src_cfg.get("api_params", {}))
    elif file_path.endswith(".json"):
        df = extractor.from_json(file_path)
    else:
        df = extractor.from_csv(file_path)

    typer.echo(f"  Extracted {len(df)} rows")

    # Transform
    typer.echo("Transforming data...")
    df = transformer.run(df)
    typer.echo(f"  {len(df)} rows after cleaning")

    # Load
    typer.echo(f"Loading into '{db_cfg['table_name']}'...")
    rows_loaded = loader.load(df, db_cfg["table_name"], pipe_cfg["batch_size"])
    typer.echo(f"  Loaded {rows_loaded} rows")

    typer.secho("Pipeline complete.", fg=typer.colors.GREEN)


if __name__ == "__main__":
    app()
