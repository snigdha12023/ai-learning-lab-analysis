"""
Task 2 — Clean and Prepare the Dataset
Cleans messy values (spaces, casing, invalid scores, duplicates) and
saves a cleaned CSV for downstream analysis.
"""

import pandas as pd
import numpy as np

# Load raw dataset
df = pd.read_csv('../data/ai_learning_lab.csv')

# Remove duplicate rows
df = df.drop_duplicates()

# Strip extra whitespace from text columns
df['student_name'] = df['student_name'].str.strip()
df['topic'] = df['topic'].str.strip()
df['tool_used'] = df['tool_used'].str.strip()

# Standardize casing (Title Case) for categorical columns
df['attendance'] = df['attendance'].str.strip().str.title()
df['lab_completed'] = df['lab_completed'].str.strip().str.title()
df['api_used'] = df['api_used'].str.strip().str.title()

# Replace invalid assignment_score values with NaN
df.loc[(df['assignment_score'] < 0) | (df['assignment_score'] > 100), 'assignment_score'] = np.nan

# Replace invalid quiz_score values with NaN
df.loc[(df['quiz_score'] < 0) | (df['quiz_score'] > 100), 'quiz_score'] = np.nan

# Replace negative study_hours with NaN
df.loc[df['study_hours'] < 0, 'study_hours'] = np.nan

# Replace out-of-range feedback_rating with NaN
df.loc[(df['feedback_rating'] < 1) | (df['feedback_rating'] > 5), 'feedback_rating'] = np.nan

# Fill missing values per the spec
df['assignment_score'] = df['assignment_score'].fillna(df['assignment_score'].mean())
df['quiz_score'] = df['quiz_score'].fillna(df['quiz_score'].mean())
df['study_hours'] = df['study_hours'].fillna(df['study_hours'].median())
df['feedback_rating'] = df['feedback_rating'].fillna(df['feedback_rating'].median())

print("Shape of cleaned dataset:")
print(df.shape)

print("\nMissing values after cleaning:")
print(df.isnull().sum())

# Save cleaned dataset as CSV (not xlsx!)
df.to_csv('../data/cleaned_ai_learning_lab.csv', index=False)
print("\nSaved cleaned dataset to data/cleaned_ai_learning_lab.csv")
