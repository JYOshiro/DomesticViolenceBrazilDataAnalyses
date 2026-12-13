import duckdb

from local_paths import database_path
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

connection = duckdb.connect(
    database_path(),
    read_only=True,
)

for query in [
    "DESCRIBE vigitel.indicadores",
    "SELECT * FROM vigitel.indicadores LIMIT 10",
    "DESCRIBE vigitel.respostas_powerbi",
    "SELECT * FROM vigitel.respostas_powerbi LIMIT 5",
]:
    print(connection.sql(query).df().to_string(index=False))
    print()
