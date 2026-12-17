import os
import sqlite3
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

con = sqlite3.connect("data/311.db")
top3 = [row[0] for row in con.execute(
    "SELECT type_name FROM cases GROUP BY type_name "
    "ORDER BY COUNT(*) DESC LIMIT 3")]

plt.figure(figsize=(10, 6))
for t in top3:
    counts = []
    for m in range(1, 13):
        n = con.execute(
            "SELECT COUNT(*) FROM cases WHERE type_name = ? "
            "AND CAST(strftime('%m', opened_at) AS INTEGER) = ?",
            (t, m)).fetchone()[0]
        counts.append(n)
    plt.plot(MONTHS, counts, marker="o", label=t)

plt.legend()
plt.xlabel("Month (2025)")
plt.ylabel("Requests opened")
plt.title("Monthly demand for the three busiest 311 request types")
plt.tight_layout()

os.makedirs("outputs", exist_ok=True)
plt.savefig("outputs/monthly-demand.png", dpi=150)
print("saved outputs/monthly-demand.png")

