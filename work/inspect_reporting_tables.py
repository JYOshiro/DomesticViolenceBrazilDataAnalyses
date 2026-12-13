import duckdb

from local_paths import database_path
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

connection = duckdb.connect(
    database_path(),
    read_only=True,
)

for query in [
    "DESCRIBE main.crimes_violencia_domestica",
    "SELECT * FROM main.crimes_violencia_domestica LIMIT 5",
    "SELECT COUNT(*) AS rows FROM main.crimes_violencia_domestica",
    "DESCRIBE sinan.raw_crime_data",
]:
    print(connection.sql(query).df().to_string(index=False))
    print()
