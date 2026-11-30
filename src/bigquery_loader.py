from pathlib import Path
from google.cloud import bigquery

PROJECT_ID = "le-wagon-leonardo"
DATASET_ID = "tiller"
DATA_DIR = Path(__file__).resolve().parents[1] / "data"

TABLAS_A_EXPORTAR = [
    "mart_store_hour",
    "mart_store_shift",
    "mart_store_product",
    "mart_store_product_day",
    "dim_calendar",   # ajusta si elegiste otras 2 tablas de apoyo
    "dim_store_schedule",
]


def export_tables_to_parquet(tables: list[str] = TABLAS_A_EXPORTAR) -> None:
    client = bigquery.Client(project=PROJECT_ID)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    for table in tables:
        query = f"SELECT * FROM `{PROJECT_ID}.{DATASET_ID}.{table}`"
        df = client.query(query).to_dataframe()
        out_path = DATA_DIR / f"{table}.parquet"
        df.to_parquet(out_path, index=False)
        size_mb = out_path.stat().st_size / (1024 * 1024)
        print(f"✓ {table}.parquet -> {len(df):,} filas ({size_mb:.2f} MB)")


if __name__ == "__main__":
    export_tables_to_parquet()
