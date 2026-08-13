import sqlite3
import csv

conn = sqlite3.connect("dataco.db")
cursor = conn.cursor()

# Read the CSV and check what we're working with
with open("DataCoSupplyChainDataset.csv", encoding="latin-1") as f:
    reader = csv.reader(f)
    headers = next(reader)

print(f"Total columns: {len(headers)}")
print()
print("Column names:")
for i, h in enumerate(headers):
    print(f"  {i}: {h}")

    # Create table and load data
# Clean column names — replace spaces and special chars with underscores
clean_headers = []
for h in headers:
    clean = h.strip().replace(" ", "_").replace("(", "").replace(")", "").replace("/", "_")
    clean_headers.append(clean)

# Build CREATE TABLE statement dynamically
columns_sql = ", ".join([f'"{col}" TEXT' for col in clean_headers])
cursor.execute(f"CREATE TABLE IF NOT EXISTS orders ({columns_sql})")

# Load all rows
with open("DataCoSupplyChainDataset.csv", encoding="latin-1") as f:
    reader = csv.reader(f)
    next(reader)  # skip header
    placeholders = ", ".join(["?" for _ in clean_headers])
    rows = list(reader)
    cursor.executemany(f"INSERT INTO orders VALUES ({placeholders})", rows)

conn.commit()

# Verify
result = cursor.execute("SELECT COUNT(*) FROM orders")
count = result.fetchone()[0]
print(f"\nLoaded {count} rows into database.")

conn.close()