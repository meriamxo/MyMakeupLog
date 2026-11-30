
import sqlite3
import csv
from datetime import datetime

conn = sqlite3.connect("makeup.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS makeup_log (
    Date TEXT,
    MakeupType TEXT,
    TimeSpentMinutes INTEGER,
    ProductsUsed INTEGER,
    Occasion TEXT,
    SatisfactionRating INTEGER
)
""")

valid_rows = []

with open("data/makeup_log.csv", "r", encoding="utf-8-sig") as file:
    reader = csv.DictReader(file)

    for line_number, row in enumerate(reader, start=2):
        try:
            date = row["Date"].strip()
            makeup_type = row["MakeupType"].strip()
            time_spent = int(row["TimeSpentMinutes"])
            products = int(row["ProductsUsed"])
            occasion = row["Occasion"].strip()
            rating = int(row["SatisfactionRating"])

            datetime.strptime(date, "%Y-%m-%d")

            if not date or not makeup_type or not occasion:
                print("Missing data on line", line_number)
                continue

            if time_spent < 0 or products < 0:
                print("Invalid number on line", line_number)
                continue

            if rating < 1 or rating > 5:
                print("Invalid rating on line", line_number)
                continue

            valid_rows.append((
                date,
                makeup_type,
                time_spent,
                products,
                occasion,
                rating
            ))

        except (ValueError, TypeError, KeyError, AttributeError):
            print("Invalid data on line", line_number)

cursor.execute("DELETE FROM makeup_log")

cursor.executemany("""
INSERT INTO makeup_log VALUES (?, ?, ?, ?, ?, ?)
""", valid_rows)

conn.commit()

print("Valid records loaded:", len(valid_rows))

cursor.execute("SELECT COUNT(*) FROM makeup_log")
print("Total makeup records:", cursor.fetchone()[0])

cursor.execute("SELECT * FROM makeup_log")

for row in cursor.fetchall():
    print(row)

cursor.execute("SELECT AVG(TimeSpentMinutes) FROM makeup_log")

average = cursor.fetchone()[0]

if average is not None:
    print("Average makeup time:", round(average, 2), "minutes")

cursor.execute("""
SELECT MakeupType, AVG(TimeSpentMinutes)
FROM makeup_log
GROUP BY MakeupType
ORDER BY AVG(TimeSpentMinutes) DESC
""")

print("Average time for each makeup style:")

for row in cursor.fetchall():
    print(row[0], ":", round(row[1], 2), "minutes")

cursor.execute("""
SELECT Occasion, AVG(TimeSpentMinutes)
FROM makeup_log
GROUP BY Occasion
ORDER BY AVG(TimeSpentMinutes) DESC
""")

print("Average makeup time for each occasion:")

for row in cursor.fetchall():
    print(row[0], ":", round(row[1], 2), "minutes")

cursor.execute("""
SELECT Date, MakeupType, SatisfactionRating
FROM makeup_log
WHERE SatisfactionRating = 5
ORDER BY Date
""")

print("Makeup sessions with a satisfaction rating of 5:")

for row in cursor.fetchall():
    print(row)

conn.close()

print("Makeup data added successfully")
