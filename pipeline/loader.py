import pandas as pd
from sqlalchemy import create_engine


class Loader:
    def __init__(self, db_url: str):
        self.engine = create_engine(db_url)

    def load(self, df: pd.DataFrame, table_name: str, batch_size: int = 1000) -> int:
        df.to_sql(
            name=table_name,
            con=self.engine,
            if_exists="append",   # never replace — always append then deduplicate
            index=False,
            chunksize=batch_size,
            method="multi"
        )
        return len(df)
