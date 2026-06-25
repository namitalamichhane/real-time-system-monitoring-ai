from src.database.db_utils import safe_read_sql


def load_metrics():
    query = """
    SELECT *
    FROM system_metrics
    """

    df = safe_read_sql(query)

    return df


if __name__ == "__main__":
    df = load_metrics()
    print(df.head())
    print()
    print(f"Rows Loaded: {len(df)}")