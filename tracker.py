from db import create_table, insert_data
from datetime import datetime

create_table()

date = str(datetime.now().date())

print("\n📌 Enter Study Details:\n")

topic = input("Topic (DSA/SQL/System Design/Python): ")
subtopic = input("Subtopic (DP, Graphs, Joins): ")
questions = int(input("Questions Solved: "))
time_spent = float(input("Time Spent (hours): "))
difficulty = input("Difficulty (Easy/Medium/Hard): ")

insert_data(date, topic, subtopic, questions, time_spent, difficulty)

print("\n✅ Study session saved!\n")