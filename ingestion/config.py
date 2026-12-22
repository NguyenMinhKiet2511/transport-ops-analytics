"""Cấu hình dùng chung cho pipeline ingestion (Tuần 2)."""

from pathlib import Path

# ---------- BigQuery ----------
PROJECT_ID = "snappy-bucksaw-516804-g9"
DATASET = "raw"
TABLE_FLIGHTS = "flights"

# ---------- Thư mục ----------
REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
RAW_DIR = DATA_DIR / "raw"

# ---------- Cột cần lấy (39 cột, Mục 3.2) ----------
COLUMNS = ['Year', 'Month', 'DayOfWeek', 'FlightDate', 'Reporting_Airline', 'Tail_Number', 'Flight_Number_Reporting_Airline', 'OriginAirportID', 'Origin', 'DestAirportID', 'Dest', 'CRSDepTime', 'DepTime', 'DepDelay', 'DepDelayMinutes', 'DepDel15', 'DepTimeBlk', 'TaxiOut', 'WheelsOff', 'WheelsOn', 'TaxiIn', 'CRSArrTime', 'ArrTime', 'ArrDelay', 'ArrDelayMinutes', 'ArrDel15', 'ArrTimeBlk', 'Cancelled', 'CancellationCode', 'Diverted', 'CRSElapsedTime', 'ActualElapsedTime', 'AirTime', 'Distance', 'CarrierDelay', 'WeatherDelay', 'NASDelay', 'SecurityDelay', 'LateAircraftDelay']

START = (2024,10)

END = (2026,9)

MONTHS = []

for year in range(START[0],END[0]+1):
    for month in range(1, 13):
        if START <= (year, month) <= END:
            MONTHS.append((year, month))


# ---------- Bảng tra cứu ----------
LOOKUP_DIR = DATA_DIR / "lookups"

LOOKUPS = {
    "L_UNIQUE_CARRIERS": "https://www.transtats.bts.gov/Download_Lookup.asp?Y11x72=Y_haVdhR_PNeeVRef",
    "L_AIRPORT_ID": "https://www.transtats.bts.gov/Download_Lookup.asp?Y11x72=Y_NVecbeg_VQ",
}

LOG_DIR = REPO_ROOT / "logs"