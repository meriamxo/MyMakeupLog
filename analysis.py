
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("makeup.db")

df = pd.read_sql("SELECT * FROM makeup_log", conn)

conn.close()

df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

print("Makeup Data:")
print(df)

print("\nAverage Makeup Time:")
print(df["TimeSpentMinutes"].mean())

print("\nAverage Time by Makeup Type:")
print(df.groupby("MakeupType")["TimeSpentMinutes"].mean())

print("\nAverage Time by Occasion:")
print(df.groupby("Occasion")["TimeSpentMinutes"].mean())

print("\nAverage Satisfaction by Makeup Type:")
print(df.groupby("MakeupType")["SatisfactionRating"].mean())

# Graph 1 - Makeup time by type
average_time = df.groupby("MakeupType")["TimeSpentMinutes"].mean()

average_time.plot(kind="bar")

plt.title("Average Makeup Time by Makeup Type")
plt.xlabel("Makeup Type")
plt.ylabel("Average Time (Minutes)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Graph 2 - Makeup time by occasion
occasion_time = df.groupby("Occasion")["TimeSpentMinutes"].mean()

occasion_time.plot(kind="bar")

plt.title("Average Makeup Time by Occasion")
plt.xlabel("Occasion")
plt.ylabel("Average Time (Minutes)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Graph 3 - Satisfaction by makeup type
satisfaction = df.groupby("MakeupType")["SatisfactionRating"].mean()

satisfaction.plot(kind="bar")

plt.title("Average Satisfaction by Makeup Type")
plt.xlabel("Makeup Type")
plt.ylabel("Average Satisfaction Rating")
plt.ylim(0, 5)
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# Graph 4 - Makeup time over dates
plt.plot(df["Date"], df["TimeSpentMinutes"], marker="o")

plt.title("Makeup Time Over Time")
plt.xlabel("Date")
plt.ylabel("Time Spent (Minutes)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
