from pathlib import Path

import pandas as pd

DATA_DIR = Path("data")

csv_files = list(DATA_DIR.glob("On_Time_*.csv"))
print("Tìm thấy file:", csv_files)

csv_path = csv_files[0]

cols = [
    "FlightDate",
    "Year",
    "Month",
    "DayOfWeek",
    "Reporting_Airline",
    "Flight_Number_Reporting_Airline",
    "Tail_Number",
    "OriginAirportID",
    "Origin",
    "DestAirportID",
    "Dest",
    "Distance",
    "CRSDepTime",
    "DepTime",
    "DepDelay",
    "DepDelayMinutes",
    "DepDel15",
    "DepTimeBlk",
    "CRSArrTime",
    "ArrTime",
    "ArrDelay",
    "ArrDelayMinutes",
    "ArrDel15",
    "ArrTimeBlk",
    "TaxiOut",
    "WheelsOff",
    "WheelsOn",
    "TaxiIn",
    "CRSElapsedTime",
    "ActualElapsedTime",
    "AirTime",
    "Cancelled",
    "CancellationCode",
    "Diverted",
    "CarrierDelay",
    "WeatherDelay",
    "NASDelay",
    "SecurityDelay",
    "LateAircraftDelay"
]

df = pd.read_csv(csv_path, usecols=cols)

output_path = DATA_DIR / "flights_2026_09_sample.csv"

float_cols = df.select_dtypes(include="float64").columns
df[float_cols] = df[float_cols].astype("Int64")

df.to_csv(output_path, index=False)


print(df.dtypes.value_counts())