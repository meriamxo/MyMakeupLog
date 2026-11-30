
import sqlite3
import csv
from datetime import date
from pathlib import Path

folder = Path(__file__).resolve().parent
database = folder / "makeup.db"
csv_file = folder / "data" / "makeup_log.csv"


def show_records():
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM makeup_log ORDER BY Date")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def average_time():
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(TimeSpentMinutes) FROM makeup_log")
    result = cursor.fetchone()[0]

    if result is not None:
        print("Average makeup time:", round(result, 2), "minutes")
    else:
        print("No records found")

    conn.close()


def makeup_types():
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT MakeupType, AVG(TimeSpentMinutes)
    FROM makeup_log
    GROUP BY MakeupType
    ORDER BY AVG(TimeSpentMinutes) DESC
    """)

    for row in cursor.fetchall():
        print(row[0], ":", round(row[1], 2), "minutes")

    conn.close()


def occasions():
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT Occasion, AVG(TimeSpentMinutes)
    FROM makeup_log
    GROUP BY Occasion
    ORDER BY AVG(TimeSpentMinutes) DESC
    """)

    for row in cursor.fetchall():
        print(row[0], ":", round(row[1], 2), "minutes")

    conn.close()


def satisfaction():
    conn = sqlite3.connect(database)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT MakeupType, AVG(SatisfactionRating)
    FROM makeup_log
    GROUP BY MakeupType
    ORDER BY AVG(SatisfactionRating) DESC
    """)

    for row in cursor.fetchall():
        print(row[0], ":", round(row[1], 2))

    conn.close()


def show_graphs():
    import pandas as pd
    import matplotlib.pyplot as plt

    conn = sqlite3.connect(database)
    df = pd.read_sql("SELECT * FROM makeup_log", conn)
    conn.close()

    if df.empty:
        print("No makeup records found")
        return

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    average = df.groupby("MakeupType")["TimeSpentMinutes"].mean()

    plt.figure()
    average.plot(kind="bar")
    plt.title("Average Makeup Time by Makeup Type")
    plt.xlabel("Makeup Type")
    plt.ylabel("Average Time (Minutes)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    occasion = df.groupby("Occasion")["TimeSpentMinutes"].mean()

    plt.figure()
    occasion.plot(kind="bar")
    plt.title("Average Makeup Time by Occasion")
    plt.xlabel("Occasion")
    plt.ylabel("Average Time (Minutes)")
    plt.xticks(rotation=0)
    plt.tight_layout()

    ratings = df.groupby("MakeupType")["SatisfactionRating"].mean()

    plt.figure()
    ratings.plot(kind="bar")
    plt.title("Average Satisfaction by Makeup Type")
    plt.xlabel("Makeup Type")
    plt.ylabel("Average Satisfaction Rating")
    plt.ylim(0, 5)
    plt.xticks(rotation=0)
    plt.tight_layout()

    plt.figure()
    plt.plot(df["Date"], df["TimeSpentMinutes"], marker="o")
    plt.title("Makeup Time Over Time")
    plt.xlabel("Date")
    plt.ylabel("Time Spent (Minutes)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()
    plt.close("all")


def add_record():
    print("\nAdd Today's Makeup Record")

    today = date.today().isoformat()
    print("Date:", today)

    print("1. Natural Glam")
    print("2. Full Glam")

    style = input("Choose makeup type: ").strip()

    if style == "1":
        makeup_type = "Natural Glam"
    elif style == "2":
        makeup_type = "Full Glam"
    else:
        print("Invalid makeup type")
        return

    print("1. College")
    print("2. Work")
    print("3. Going Out")

    choice = input("Choose occasion: ").strip()

    if choice == "1":
        occasion = "College"
    elif choice == "2":
        occasion = "Work"
    elif choice == "3":
        occasion = "Going Out"
    else:
        print("Invalid occasion")
        return

    try:
        time_spent = int(input("Time spent in minutes: "))
        products = int(input("Number of products used: "))
        rating = int(input("Satisfaction rating (1-5): "))

    except ValueError:
        print("Please enter whole numbers")
        return

    if time_spent < 0 or products < 0:
        print("Time and products cannot be negative")
        return

    if rating < 1 or rating > 5:
        print("Rating must be between 1 and 5")
        return

    new_record = (
        today,
        makeup_type,
        time_spent,
        products,
        occasion,
        rating
    )

    conn = sqlite3.connect(database)

    try:
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO makeup_log VALUES (?, ?, ?, ?, ?, ?)
        """, new_record)

        with open(csv_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(new_record)

        conn.commit()
        print("Makeup record added successfully")

    except (sqlite3.Error, OSError) as error:
        conn.rollback()
        print("Error adding record:", error)

    finally:
        conn.close()


while True:
    print("\nMy Makeup Log")
    print("1. View all makeup records")
    print("2. Average makeup time")
    print("3. Average time by makeup type")
    print("4. Average time by occasion")
    print("5. Average satisfaction by makeup type")
    print("6. View graphs")
    print("7. Add today's makeup record")
    print("8. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        show_records()
    elif choice == "2":
        average_time()
    elif choice == "3":
        makeup_types()
    elif choice == "4":
        occasions()
    elif choice == "5":
        satisfaction()
    elif choice == "6":
        show_graphs()
    elif choice == "7":
        add_record()
    elif choice == "8":
        print("Goodbye")
        break
    else:
        print("Invalid choice. Try again.")
