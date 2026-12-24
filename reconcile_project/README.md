# Order & Settlement Reconciliation (Python +SQLite)

Skrip otomatis untuk membersihkan data transaksi mentah, menyimpannya ke database SQLite lokal, dan mencocokkannya dengan data settlement guna menemukan selisih nominal maupun data yang belum/tidak tercatat.

## Cara Menjalankan
1. Pastikan `pandas` sudah terpasang (`pip install pandas`).
2. Jalankan perintah:
    ```bash
    python reconcile.py