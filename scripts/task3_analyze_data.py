"""
Task 3 — Analyze the Learning Data
Computes total_score, assigns performance_level, and prints summary
statistics and groupings using Pandas and NumPy.
"""

import pandas as pd
import numpy as np

df = pd.read_csv('../data/cleaned_ai_learning_lab.csv')

# total_score = assignment_score + quiz_score
df['total_score'] = df['assignment_score'] + df['quiz_score']

# performance_level buckets (mutually exclusive, boundaries inclusive per spec)
conditions = [
    (df['total_score'] >= 160),
    (df['total_score'] >= 120) & (df['total_score'] <= 159),
    (df['total_score'] >= 80) & (df['total_score'] <= 119),
    (df['total_score'] < 80),
]
choices = ['Excellent', 'Good', 'Average', 'Needs Support']
df['performance_level'] = np.select(conditions, choices, default='Unclassified')

print("Average assignment score:", df['assignment_score'].mean())
print("Average quiz score:", df['quiz_score'].mean())
print("Average study hours:", df['study_hours'].mean())

print("\nStudent count by performance level:")
print(df['performance_level'].value_counts())

print("\nAverage total score by topic:")
print(df.groupby('topic')['total_score'].mean())

print("\nAverage total score by batch:")
print(df.groupby('batch')['total_score'].mean())

print("\nStudents marked as 'Needs Support':")
print(df[df['performance_level'] == 'Needs Support'][['student_name', 'total_score']])
