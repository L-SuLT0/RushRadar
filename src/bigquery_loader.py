from google.cloud import bigquery
import pandas as pd

PROJECT_ID = "le-wagon-leonardo"
DATASET_ID = "tiller"

def load_table(table_name: str, limit: int = None) -> pd.DataFrame:
    client = bigquery.Client(project=PROJECT_ID)
    query = f"SELECT * FROM `{PROJECT_ID}.{DATASET_ID}.{table_name}`"
    if limit:
        query += f" LIMIT {limit}"
    return client.query(query).to_dataframe()
