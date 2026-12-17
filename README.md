# Minneapolis 311 in 2025

I analyzed Minneapolis's 2025 311 requests to see when demand peaked and which high-volume request types took longest to close. Parking violations dominate the queue: across the two channel labels the city logs them under, they are 17.5% of all 98,883 cases, and their monthly volume swings from about 600 in winter to over 1,000 in late summer.

![Monthly demand for the three busiest 311 request types](outputs/monthly-demand.png)

## What I found

- Parking, animal and vehicle complaints fill the queue. The top ten request types cover about 54% of all 2025 cases, led by Parking Violation Complaint (10.1%), Animal Complaint - Livability (8.5%) and Parking Violation - Open311 (7.5%).
- Demand peaks July through September. All three busiest types climb from winter lows into a late-summer peak; parking complaints also jump in December and January.
- High volume closes fast. Parking and animal complaints close in a median of about 2.4 hours, while snow, ice and street work runs 17 to 21 hours.
- Graffiti reported through the Open311 app has the lowest 7-day close rate of any busy type: 37.9%, against 97-100% for water and permit categories.

## Method

The City of Minneapolis publishes its 311 data as a free CSV export (about 23 MB, no sign-in). I loaded the 2025 export into SQLite with Python, keeping the newest record per case ID and counting data-quality issues instead of hiding them: 98,884 raw rows became 98,883 unique cases after one duplicate. Four SQL queries answer the questions above; chart.py redraws the chart from the same database.

## Limitations

- A recorded close does not prove the issue was fixed, and closure conventions vary by case type. Two categories show a 0.0-hour median, which indicates auto-closed records rather than instant field work.
- The city logs some request types under separate labels per reporting channel (for example Open311 vs phone). I kept those labels separate and noted where they combine.
- December cases are excluded from the 7-day close rate so every case gets a full week of observation; open cases stay in the denominator.
- The export has no timezone; all month and duration calculations use the exported clock as-is.

## Rerun it

1. Download the 2025 CSV from the City of Minneapolis open data portal and save it as data/311_2025.csv.
2. python -m pip install -r requirements.txt
3. python load_data.py  (rebuilds data/311.db and prints the data-quality report)
4. Run the four SQL files with: sqlite3 -header -column data/311.db < 01_top_types.sql  (same for 02, 03, 04)
5. python chart.py  (writes outputs/monthly-demand.png)

Dataset: City of Minneapolis 311 requests, 2025 export, downloaded December 16, 2026.

