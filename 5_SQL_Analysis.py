import pandas as pd
import sqlite3

print("Loading cleaned dataset...")

# Load dataset
df = pd.read_csv("spacex_cleaned.csv")

# Create SQLite in-memory database
conn = sqlite3.connect(":memory:")

# Write dataframe to SQL table
df.to_sql("spacex", conn, index=False, if_exists="replace")

print("Running SQL queries...")

# 1. Total launches
query1 = "SELECT COUNT(*) AS total_launches FROM spacex;"
print("\nTotal Launches:")
print(pd.read_sql_query(query1, conn))

# 2. Successful launches
query2 = "SELECT COUNT(*) AS successful_launches FROM spacex WHERE success = 1;"
print("\nSuccessful Launches:")
print(pd.read_sql_query(query2, conn))

# 3. Launches by launch site
query3 = """
SELECT launchpad, COUNT(*) AS launches
FROM spacex
GROUP BY launchpad
ORDER BY launches DESC;
"""
print("\nLaunches by Launch Site:")
print(pd.read_sql_query(query3, conn))

# 4. Success rate by launch site
query4 = """
SELECT launchpad,
       SUM(success) * 100.0 / COUNT(*) AS success_rate
FROM spacex
GROUP BY launchpad;
"""
print("\nSuccess Rate by Launch Site:")
print(pd.read_sql_query(query4, conn))

conn.close()

print("\nSQL analysis complete.")