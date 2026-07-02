"""
Task 1 — Load and Explore the Dataset
Loads the raw AI Learning Lab dataset and prints basic exploratory info.
"""

import pandas as pd

# Load dataset
df = pd.read_csv('../data/ai_learning_lab.csv')

# Basic exploration
print("Shape of dataset:")
print(df.shape)

print("\nFirst 5 rows:")
print(df.head())

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types and info:")
df.info()

print("\nMissing value count per column:")
print(df.isnull().sum())

print("\nNumber of duplicate rows:")
print(df.duplicated().sum())

print("\nValue counts for 'topic':")
print(df['topic'].value_counts())

print("\nValue counts for 'attendance':")
print(df['attendance'].value_counts())
