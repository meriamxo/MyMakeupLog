
import sqlite3

def show_records():
    conn = sqlite3.connect("makeup.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM makeup_log ORDER BY Date")

    for row in cursor.fetchall():
        print(row)

    conn.close()


def average_time():
    conn = sqlite3.connect("makeup.db")
    cursor = conn.cursor()

    cursor.execute("SELECT AVG(TimeSpentMinutes) FROM makeup_log")
    result = cursor.fetchone()[0]

    if result is not None:
        print("Average makeup time:", round(result, 2), "minutes")
    else:
        print("No records found")

    conn.close()


def makeup_types():
    conn = sqlite3.connect("makeup.db")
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
    conn = sqlite3.connect("makeup.db")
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
    conn = sqlite3.connect("makeup.db")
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


while True:
    print("\nMy Makeup Log")
    print("1. View all makeup records")
    print("2. Average makeup time")
    print("3. Average time by makeup type")
    print("4. Average time by occasion")
    print("5. Average satisfaction by makeup type")
    print("6. Exit")

    choice = input("Enter your choice: ")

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
        print("Goodbye")
        break
    else:
        print("Invalid choice. Try again.")
