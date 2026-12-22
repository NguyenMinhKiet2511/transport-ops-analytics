"""Load dữ liệu BTS từng tháng vào BigQuery (raw.flights).

Chạy từ thư mục gốc repo:  python -m ingestion.load_to_bigquery
"""

from google.cloud import bigquery

from ingestion.config import COLUMNS, DATASET, MONTHS, PROJECT_ID, RAW_DIR, TABLE_FLIGHTS

import zipfile

import pandas as pd

from ingestion.config import COLUMNS, RAW_DIR
from ingestion.download_bts import FILE_PATTERN

from ingestion.log_utils import get_logger

logger = get_logger("load_to_bigquery")

def read_month(year,month):
    """Đọc file zip của 1 tháng, trả về DataFrame đã chọn cột và ép kiểu."""
    zip_path = RAW_DIR / FILE_PATTERN.format(year=year,month=month)

    with zipfile.ZipFile(zip_path) as zf:
        csv_name = [name for name in zf.namelist() if name.endswith(".csv")][0]
        with zf.open(csv_name) as f:
            df = pd.read_csv(f,usecols=COLUMNS,low_memory=False)

        # Ngày bay: chuỗi -> kiểu date
        df["FlightDate"] = pd.to_datetime(df["FlightDate"]).dt.date

        #  ép các cột float64 sang Int64
        float_cols = df.select_dtypes(include=["float64"]).columns

        df[float_cols] = df[float_cols].astype("Int64")
        # thêm cột YearMonth (vd 202609)
        df["YearMonth"] = df["Year"] * 100 + df["Month"]

        
    return df

def load_month(client, df, year, month):
    """Ghi DataFrame vào đúng partition YearMonth của raw.flights (ghi đè)."""
    year_month = year * 100 + month
    table_id = f"{PROJECT_ID}.{DATASET}.{TABLE_FLIGHTS}${year_month}"

    # Phiếu yêu cầu BigQuery phải làm gì
    job_config = bigquery.LoadJobConfig(
        # Xóa data hiện tại rồi mới ghi đè
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
        # Chia từng ngăn cho bảng theo cột YearMonth
        range_partitioning=bigquery.RangePartitioning(
            field="YearMonth",
            range_=bigquery.PartitionRange(start=202001, end=203001, interval=1),
        ),
    )

    #Gửi lên bigquery
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    job.result()
    logger.info(f"[ok] {year}-{month:02d}: {job.output_rows} dòng -> {table_id}")
    return job.output_rows

def main():
    client = bigquery.Client()
    total = 0
    for year, month in MONTHS:
        df = read_month(year, month)
        rows = load_month(client,df,year,month)
        total += rows
    logger.info(f"Tổng {total:,} dòng")

if __name__ == "__main__":
    main()

