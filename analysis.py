
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("makeup.db")

df = pd.read_sql("SELECT * FROM makeup_log", conn)

conn.close()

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

average_time = df.groupby("MakeupType")["TimeSpentMinutes"].mean()

average_time.plot(kind="bar")

plt.title("Average Makeup Time by Makeup Type")
plt.xlabel("Makeup Type")
plt.ylabel("Average Time (Minutes)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
