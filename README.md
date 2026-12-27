# Order & Settlement Reconciliation (Python + SQLite)

Automated script for cleaning raw transaction data, storing it in a local SQLite database, and reconciling order records against records to flag amount mismatches, missing settlements, or unmatched entries.

## Project Structure
- `reconcile_project/reconcile.py` - Cleans raw CSV data, loads tables into SQLite (`reconcile.db`), runs SQL reconciliation, and exports reports (`reconciliation_report.csv` and `mismatch_only.csv`).
- `reconcile_project/check_mismatch.sql` - SQL query comparing `orders` and `settlements` using `LEFT JOIN`, `UNION`, `COALESCE`, and `CASE WHEN`.
- `reconcile_project/orders_raw.csv` - Sample raw order data with whitespace, mixed date formats, and duplicate rows.
- `reconcile_project/settlements_raw.csv` - Sample settlement data with amount differences and unmatched records.

## How to Run
1. Install `pandas` if not already installed:
   ```bash
   pip install pandas
   ```
2. Navigate into `reconcile_project` and run:
   ```bash
   cd reconcile_project
   python reconcile.py
   ```

## Reconciliation Statuses
- `COCOK`: Order amount and settled amount match.
- `NOMINAL_SELISIH`: Matching `order_id`, but different amounts.
- `BELUM_MASUK_SETTLEMENT`: Present in `orders`, missing in `settlements`.
- `HANYA_DI_SETTLEMENT`: Present in `settlements`, not found in `orders`.
