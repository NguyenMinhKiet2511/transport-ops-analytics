"""Tải file zip On-Time Performance của BTS theo từng tháng.

Chạy từ thư mục gốc repo:  python -m ingestion.download_bts
"""

import time

import requests

from ingestion.config import MONTHS, RAW_DIR

from ingestion.log_utils import get_logger

logger = get_logger("download_bts")

BASE_URL = "https://transtats.bts.gov/PREZIP"
FILE_PATTERN = "On_Time_Reporting_Carrier_On_Time_Performance_1987_present_{year}_{month}.zip"

MAX_RETRIES = 3      # thử tối đa 3 lần mỗi tháng
WAIT_SECONDS = 10    # chờ 10 giây giữa các lần thử


def download_month(year, month):
    """Tải file zip của 1 tháng. Trả về đường dẫn file đã có trên máy."""
    file_name = FILE_PATTERN.format(year=year, month=month)
    target = RAW_DIR / file_name

    # 1) Đã có file thì bỏ qua (idempotent)
    if target.exists():
        logger.info(f"[skip] {year}-{month:02d} đã có file")
        return target

    url = f"{BASE_URL}/{file_name}"
    temp = target.with_suffix(".part")

    # 2) Tải, lỗi thì thử lại
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            logger.info(f"[download] {year}-{month:02d} (lần {attempt}/{MAX_RETRIES})")
            with requests.get(url, stream=True, timeout=60) as response:
                response.raise_for_status()
                with open(temp, "wb") as f:
                    for chunk in response.iter_content(chunk_size=1024 * 1024):
                        f.write(chunk)

            # 3) Tải trọn vẹn rồi mới đổi tên .part -> .zip
            temp.rename(target)
            logger.info(f"[ok] {year}-{month:02d}")
            return target

        except requests.HTTPError as error:
            if error.response.status_code == 404:
                raise    # file không tồn tại -> thử lại cũng vô ích, dừng luôn
            logger.info(f"[retry] lỗi HTTP: {error}")
        except requests.RequestException as error:
            logger.info(f"[retry] lỗi mạng: {error}")

        if attempt < MAX_RETRIES:
            time.sleep(WAIT_SECONDS)

    raise RuntimeError(f"Tải {year}-{month:02d} thất bại sau {MAX_RETRIES} lần")


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    for year, month in MONTHS:
        download_month(year, month)
    logger.info("Xong tất cả các tháng.")


if __name__ == "__main__":
    main()