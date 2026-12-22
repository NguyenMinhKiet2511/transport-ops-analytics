"""Tải và load 2 bảng tra cứu (hãng bay, sân bay) vào BigQuery."""

# import requests, pandas (as pd), bigquery
import pandas as pd

import requests

from google.cloud import bigquery
# import từ config: LOOKUPS, LOOKUP_DIR, PROJECT_ID, DATASET

from ingestion.config import LOOKUPS, LOOKUP_DIR, PROJECT_ID, DATASET

from ingestion.log_utils import get_logger

logger = get_logger("load_lookups")

def download_lookup(name, url):
    """Tải 1 bảng tra cứu về máy, trả về đường dẫn file CSV."""
    # tạo đường dẫn file: LOOKUP_DIR / tên file (name + ".csv") -> được csv_path
    csv_path = LOOKUP_DIR / (name + ".csv")
    # gửi yêu cầu tải url (có timeout) -> được response
    response = requests.get(url, timeout=60)
    # kiểm tra lỗi HTTP
    response.raise_for_status()
    # mở csv_path để ghi nhị phân, ghi nội dung response vào
    with open(csv_path,'wb') as f:
        f.write(response.content)
    # in thông báo đã tải
    logger.info(f"[ok] đã tải {name}")

    # trả về csv_path
    return csv_path


def load_lookup(client, name, csv_path):
    """Đọc CSV và ghi đè cả bảng trên BigQuery, trả về số dòng."""
    # đọc csv_path bằng pandas -> được df (thử UTF-8, lỗi thì dùng Latin-1)
    try:
        df = pd.read_csv(csv_path, keep_default_na=False)
    except UnicodeDecodeError:
        logger.info(f"[info] {name}: không phải UTF-8, đọc lại bằng latin-1")
        df = pd.read_csv(csv_path, encoding="latin-1",keep_default_na=False)
    # tạo table_id dạng project.dataset.tên_bảng, tên bảng VIẾT THƯỜNG -> được table_id
    table_id = f"{PROJECT_ID}.{DATASET}.{name.lower()}"
    # tạo job_config chỉ có WRITE_TRUNCATE (không cần partition)
    job_config = bigquery.LoadJobConfig(
        write_disposition=bigquery.WriteDisposition.WRITE_TRUNCATE,
    )
    # load df lên table_id -> được job
    job = client.load_table_from_dataframe(df, table_id, job_config=job_config)
    # chờ job xong
    job.result()
    # in tên bảng và số dòng
    logger.info(f"[ok] {table_id}: {job.output_rows} dòng")
    # trả về số dòng
    return job.output_rows

def main():
    # tạo thư mục LOOKUP_DIR (kể cả thư mục cha, không lỗi nếu đã có)
    LOOKUP_DIR.mkdir(parents=True, exist_ok=True)
    # tạo kết nối BigQuery -> được client
    client = bigquery.Client()
    # với mỗi (name, url) trong LOOKUPS:
    for name, url in LOOKUPS.items():
        # tải -> được csv_path
        csv_path = download_lookup(name, url)
        # load
        load_lookup(client, name, csv_path)

if __name__ == "__main__":
    main()

    


# khối chạy main() khi chạy trực tiếp file