import csv
import sqlite3
import datetime as dt
from collections import Counter

CSV_PATH = "data/311_2025.csv"
DB_PATH = "data/311.db"
DATE_FMT = "%m/%d/%Y %I:%M:%S %p"

def parse_date(value):
    if not value:
        return None
    try:
        return dt.datetime.strptime(value, DATE_FMT).isoformat()
    except ValueError:
        return None

# 1. Read every row, keep the newest record for each case ID.
cases = {}
stats = Counter()
with open(CSV_PATH, encoding="utf-8-sig", newline="") as f:
    for row in csv.DictReader(f):
        stats["raw_rows"] += 1
        cid = row["CASEID"]
        if cid in cases:
            stats["duplicate_rows"] += 1
            old = cases[cid]
            new_key = (row["LastUpdateDate"], int(row["OBJECTID"]))
            old_key = (old["LastUpdateDate"], int(old["OBJECTID"]))
            if new_key <= old_key:
                continue
        cases[cid] = row

# 2. Parse dates, count problems instead of hiding them.
clean = []
for row in cases.values():
    opened = parse_date(row["OPENEDDATETIME"])
    closed = parse_date(row["CLOSEDDATETIME"])
    if not row["OPENEDDATETIME"]:
        stats["missing_opened"] += 1
    if row["CASESTATUS"] == "0" and not closed:
        stats["closed_missing_close_date"] += 1
    if opened and closed and closed < opened:
        stats["negative_duration"] += 1
    clean.append((row["CASEID"], int(row["OBJECTID"]), row["TYPENAME"],
                  opened, int(row["CASESTATUS"]), closed,
                  parse_date(row["LastUpdateDate"])))

# 3. Load one row per case into SQLite.
con = sqlite3.connect(DB_PATH)
con.execute("DROP TABLE IF EXISTS cases")
con.execute("""CREATE TABLE cases (
    case_id TEXT PRIMARY KEY,
    object_id INTEGER,
    type_name TEXT,
    opened_at TEXT,
    status INTEGER,
    closed_at TEXT,
    updated_at TEXT
)""")
con.executemany("INSERT INTO cases VALUES (?,?,?,?,?,?,?)", clean)
con.commit()

print(f"raw rows: {stats['raw_rows']}")
print(f"duplicate rows skipped: {stats['duplicate_rows']}")
print(f"cases loaded: {len(clean)}")
print(f"missing opened date: {stats['missing_opened']}")
print(f"closed cases missing close date: {stats['closed_missing_close_date']}")
print(f"negative durations: {stats['negative_duration']}")

