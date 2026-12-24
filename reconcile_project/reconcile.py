import sqlite3
import pandas as pd

# 1. Baca data mentah
orders = pd.read_csv("orders_raw.csv")
settlements = pd.read_csv("settlements_raw.csv")

# 2. Bersihkan data orders
orders["customer_name"] = orders["customer_name"].str.strip().str.title()
orders["order_date"] = pd. to_datetime(orders["order_date"], format="mixed").dt.strftime("%Y-%m-%d")
orders = orders.drop_duplicates(subset=["order_id"])

# 3. Simpan ke SQLite lokal
conn = sqlite3.connect("reconcile.db")
orders.to_sql("orders", conn, if_exists="replace", index=False)
settlements.to_sql("settlements", conn, if_exists="replace", index=False)

# 4. Jalankan kueri SQL dari file terpisah
with open("check_mismatch.sql", "r", encoding="utf-8") as f:
    query = f.read()

result = pd.read_sql_query(query, conn)
conn.close()

# 5. Tampilkan & ekspor hasil
print("\n=== HASIL REKONSILIASI ===")
print(result.to_string(index=False))

result.to_csv("reconsiliation_report.csv", index=False)
print("\nLaporan tersimpan ke: reconciliation_report.csv")