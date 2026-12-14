Q2: TỶ LỆ ON-TIME VÀ TỶ LỆ HỦY HẰNG THÁNG
SELECT
    AVG(1 - ArrDel15) * 100 AS OnTimeRatePct,
    AVG(Cancelled) * 100 AS CancellationRatePct,
FROM `snappy-bucksaw-516804-g9.raw.flights_sample`;

Q3: XẾP HẠNG ON-TIME THEO CHUYẾN BAY
SELECT
    Reporting_Airline,
    COUNT(*) AS TotalFlights,
    AVG(1 - ArrDel15) * 100 AS OnTimeRatePct,
FROM `snappy-bucksaw-516804-g9.raw.flights_sample`
GROUP BY Reporting_Airline
ORDER BY AVG(1 - ArrDel15) * 100 DESC;

Q4: TỶ TRỌNG 5 NGUYÊN NHÂN
WITH totals AS (
  SELECT
    SUM(CarrierDelay)      AS carrier_min,
    SUM(WeatherDelay)      AS weather_min,
    SUM(NASDelay)          AS nas_min,
    SUM(SecurityDelay)     AS security_min,
    SUM(LateAircraftDelay) AS late_aircraft_min
  FROM `snappy-bucksaw-516804-g9.raw.flights_sample`
),

with_total AS (
  SELECT
    *,
    carrier_min + weather_min + nas_min + security_min + late_aircraft_min AS total_delay_min
  FROM totals
)

SELECT
  total_delay_min,
  ROUND(SAFE_DIVIDE(carrier_min,       total_delay_min) * 100, 1) AS carrier_pct,
  ROUND(SAFE_DIVIDE(weather_min,       total_delay_min) * 100, 1) AS weather_pct,
  ROUND(SAFE_DIVIDE(nas_min,           total_delay_min) * 100, 1) AS nas_pct,
  ROUND(SAFE_DIVIDE(security_min,      total_delay_min) * 100, 1) AS security_pct,
  ROUND(SAFE_DIVIDE(late_aircraft_min, total_delay_min) * 100, 1) AS late_aircraft_pct
FROM with_total

Q5 TỶ LỆ ON-TIME THEO KHUNG GIỜ KHỞI HÀNH
SELECT
  DepTimeBlk,
  COUNT(ArrDel15) AS completed_flights,
  ROUND(AVG(1 - ArrDel15) * 100, 1) AS on_time_rate_pct
FROM `snappy-bucksaw-516804-g9.raw.flights_sample`
GROUP BY DepTimeBlk
ORDER BY DepTimeBlk




