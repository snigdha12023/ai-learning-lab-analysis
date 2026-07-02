"""
Task 4 — Visualize and Export the Report
Creates charts summarizing learning performance and exports a JSON summary.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import json

df = pd.read_csv('../data/cleaned_ai_learning_lab.csv')

df['total_score'] = df['assignment_score'] + df['quiz_score']

conditions = [
    (df['total_score'] >= 160),
    (df['total_score'] >= 120) & (df['total_score'] <= 159),
    (df['total_score'] >= 80) & (df['total_score'] <= 119),
    (df['total_score'] < 80),
]
choices = ['Excellent', 'Good', 'Average', 'Needs Support']
df['performance_level'] = np.select(conditions, choices, default='Unclassified')

# Chart 1: Average total_score by topic
plt.figure(figsize=(10, 6))
df.groupby('topic')['total_score'].mean().plot(kind='bar')
plt.title('Average Total Score by Topic')
plt.xlabel('Topic')
plt.ylabel('Average Total Score')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../outputs/charts/topic_score_chart.png')
plt.close()

# Chart 2: Student count by performance_level
plt.figure(figsize=(8, 6))
df['performance_level'].value_counts().plot(kind='bar')
plt.title('Student Count by Performance Level')
plt.xlabel('Performance Level')
plt.ylabel('Number of Students')
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig('../outputs/charts/performance_level_chart.png')
plt.close()

# Chart 3: Attendance distribution
plt.figure(figsize=(8, 8))
df['attendance'].value_counts().plot(kind='pie', autopct='%1.1f%%')
plt.title('Attendance Distribution')
plt.ylabel('')
plt.tight_layout()
plt.savefig('../outputs/charts/attendance_chart.png')
plt.close()

# Chart 4: Average study_hours by topic
plt.figure(figsize=(10, 6))
df.groupby('topic')['study_hours'].mean().plot(kind='line', marker='o')
plt.title('Average Study Hours by Topic')
plt.xlabel('Topic')
plt.ylabel('Average Study Hours')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('../outputs/charts/study_hours_chart.png')
plt.close()

# Summary dictionary — cast every numeric value to native Python float/int
# so json.dump doesn't choke on NumPy float64 types.
summary = {
    'Total number of students': int(len(df)),
    'Average assignment score': float(df['assignment_score'].mean()),
    'Average quiz score': float(df['quiz_score'].mean()),
    'Average study hours': float(df['study_hours'].mean()),
    'Most common topic': df['topic'].mode()[0],
}

with open('../outputs/reports/learning_summary.json', 'w') as f:
    json.dump(summary, f, indent=4)

print("Charts saved to outputs/charts/")
print("Summary saved to outputs/reports/learning_summary.json")
print(json.dumps(summary, indent=4))
