import duckdb

from local_paths import database_path

connection = duckdb.connect(
    database_path(),
    read_only=True,
)
print(
    connection.sql(
        """
        SELECT holiday_name, COUNT(*) AS incident_count
        FROM analytics.vw_sinan_incidents_daily
        WHERE holiday_name IS NOT NULL
        GROUP BY 1
        ORDER BY 2 DESC
        """
    ).df().to_string(index=False)
)
