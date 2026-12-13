import duckdb

from local_paths import database_path

connection = duckdb.connect(
    database_path(),
    read_only=True,
)
print(
    connection.sql(
        """
        SELECT table_schema, table_name, table_type
        FROM information_schema.tables
        ORDER BY table_schema, table_name
        """
    ).df().to_string(index=False)
)
