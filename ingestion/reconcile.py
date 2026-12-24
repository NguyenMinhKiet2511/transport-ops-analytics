"""Đối soát số dòng theo tháng: file gốc (zip) so với BigQuery."""

import zipfile

import pandas as pd
from google.cloud import bigquery

from ingestion.config import DATASET, MONTHS, PROJECT_ID, RAW_DIR, TABLE_FLIGHTS
from ingestion.download_bts import FILE_PATTERN
from ingestion.log_utils import get_logger

logger = get_logger("reconcile")

QUERY = f"""
SELECT 
YearMonth, 
COUNT(YearMonth) as n
FROM `{PROJECT_ID}.{DATASET}.{TABLE_FLIGHTS}`
GROUP BY YearMonth
"""


def count_source_rows(year, month):
    """Đếm số dòng dữ liệu trong file CSV gốc của 1 tháng."""
    zip_path = RAW_DIR / FILE_PATTERN.format(year=year, month=month)
    with zipfile.ZipFile(zip_path) as zf:
        csv_name = [name for name in zf.namelist() if name.endswith(".csv")][0]
        with zf.open(csv_name) as f:
            df = pd.read_csv(f, usecols=['FlightDate'])                # 1
    return len(df)                        # 2


def count_bq_rows(client):
    """Trả về dict {YearMonth: số dòng} từ BigQuery."""
    rows = client.query(QUERY).result()                         # 3
    return {row.YearMonth: row.n for row in rows}


def main():
    client = bigquery.Client()
    bq_counts = count_bq_rows(client)                                      # 4
    mismatches = 0
    for year, month in MONTHS:
        ym = year * 100 + month
        src = count_source_rows(year, month)                                            # 5
        bq = bq_counts.get(ym, 0)
        if src == bq:
            logger.info(f"[khớp] {ym}: {src:,}")
        else:
            logger.warning(f"[LỆCH] {ym}: file={src:,} bigquery={bq:,} chênh={src - bq:,}")
            mismatches += 1
    logger.info(f"Kết quả: {len(MONTHS) - mismatches}/{len(MONTHS)} tháng khớp")


if __name__ == "__main__":
    main()                                                      # 6   