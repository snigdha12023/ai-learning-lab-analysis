"""
Task 5 (Bonus) — Simple SQLite Querying
Stores the cleaned dataset in SQLite and runs summary SQL queries.
"""

import sqlite3
import pandas as pd

df = pd.read_csv('../data/cleaned_ai_learning_lab.csv')
df['total_score'] = df['assignment_score'] + df['quiz_score']

conn = sqlite3.connect('../data/learning_lab.db')
df.to_sql('student_learning', conn, if_exists='replace', index=False)

print("Query 1: Average assignment score by topic")
query1 = """
SELECT topic, AVG(assignment_score) AS avg_assignment_score
FROM student_learning
GROUP BY topic;
"""
result1 = pd.read_sql_query(query1, conn)
print(result1)
print()

print("Query 2: Student count by batch")
query2 = """
SELECT batch, COUNT(*) AS student_count
FROM student_learning
GROUP BY batch;
"""
result2 = pd.read_sql_query(query2, conn)
print(result2)
print()

print("Query 3: Students with total score below 80")
query3 = """
SELECT student_name, total_score
FROM student_learning
WHERE total_score < 80;
"""
result3 = pd.read_sql_query(query3, conn)
print(result3)

conn.close()
