# ==========================================
# DATA VISUALIZATION PROJECT USING PYTHON
# ==========================================
# This project demonstrates:
# 1. Loading and exploring data
# 2. Cleaning data
# 3. Creating visualizations using Matplotlib and Seaborn
# 4. Building insightful charts and dashboards
# 5. Storytelling with data
# ==========================================

# -----------------------------
# STEP 1: IMPORT LIBRARIES
# -----------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Style settings
sns.set(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

# -----------------------------
# STEP 2: LOAD DATASET
# -----------------------------
# Using Seaborn's built-in dataset
# You can replace this with your own CSV file
# Example:
# df = pd.read_csv('your_dataset.csv')

df = sns.load_dataset('tips')

# -----------------------------
# STEP 3: EXPLORE THE DATA
# -----------------------------
print("\nFIRST 5 ROWS OF DATASET")
print(df.head())

print("\nDATASET INFORMATION")
print(df.info())

print("\nSTATISTICAL SUMMARY")
print(df.describe())

print("\nMISSING VALUES")
print(df.isnull().sum())

# -----------------------------
# STEP 4: DATA CLEANING
# -----------------------------
# Remove duplicates if any

df = df.drop_duplicates()

# Fill missing values if any
# Example:
# df['column_name'].fillna(df['column_name'].mean(), inplace=True)

print("\nDATA AFTER CLEANING")
print(df.head())

# -----------------------------
# STEP 5: BASIC VISUALIZATIONS
# -----------------------------

# 1. Histogram
plt.figure(figsize=(8, 5))
plt.hist(df['total_bill'], bins=20)
plt.title('Distribution of Total Bill')
plt.xlabel('Total Bill')
plt.ylabel('Frequency')
plt.show()

# -----------------------------
# 2. Count Plot
plt.figure(figsize=(7, 5))
sns.countplot(x='day', data=df)
plt.title('Customer Count by Day')
plt.xlabel('Day')
plt.ylabel('Count')
plt.show()

# -----------------------------
# 3. Bar Plot
plt.figure(figsize=(8, 5))
sns.barplot(x='day', y='total_bill', data=df)
plt.title('Average Total Bill by Day')
plt.xlabel('Day')
plt.ylabel('Average Bill')
plt.show()

# -----------------------------
# 4. Scatter Plot
plt.figure(figsize=(8, 5))
sns.scatterplot(x='total_bill', y='tip', hue='sex', data=df)
plt.title('Total Bill vs Tip')
plt.xlabel('Total Bill')
plt.ylabel('Tip')
plt.show()

# -----------------------------
# 5. Line Plot
# Create a sample line chart using grouped data

avg_bill = df.groupby('size')['total_bill'].mean()

plt.figure(figsize=(8, 5))
plt.plot(avg_bill.index, avg_bill.values, marker='o')
plt.title('Average Bill by Group Size')
plt.xlabel('Group Size')
plt.ylabel('Average Bill')
plt.show()

# -----------------------------
# 6. Box Plot
plt.figure(figsize=(8, 5))
sns.boxplot(x='day', y='total_bill', data=df)
plt.title('Total Bill Distribution by Day')
plt.xlabel('Day')
plt.ylabel('Total Bill')
plt.show()

# -----------------------------
# 7. Violin Plot
plt.figure(figsize=(8, 5))
sns.violinplot(x='day', y='tip', data=df)
plt.title('Tip Distribution by Day')
plt.xlabel('Day')
plt.ylabel('Tip')
plt.show()

# -----------------------------
# 8. Pie Chart
# Pie chart for gender distribution

gender_counts = df['sex'].value_counts()

plt.figure(figsize=(6, 6))
plt.pie(gender_counts.values,
        labels=gender_counts.index,
        autopct='%1.1f%%')
plt.title('Gender Distribution')
plt.show()

# -----------------------------
# STEP 6: ADVANCED VISUALIZATIONS
# -----------------------------

# 1. Heatmap
plt.figure(figsize=(8, 6))
correlation = df.corr(numeric_only=True)
sns.heatmap(correlation,
            annot=True,
            cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.show()

# -----------------------------
# 2. Pair Plot
sns.pairplot(df, hue='sex')
plt.show()

# -----------------------------
# STEP 7: DASHBOARD STYLE VISUALIZATION
# -----------------------------

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

# Dashboard Chart 1
sns.histplot(df['total_bill'], bins=20, ax=axes[0, 0])
axes[0, 0].set_title('Bill Distribution')

# Dashboard Chart 2
sns.barplot(x='day', y='tip', data=df, ax=axes[0, 1])
axes[0, 1].set_title('Average Tip by Day')

# Dashboard Chart 3
sns.scatterplot(x='total_bill', y='tip', data=df, ax=axes[1, 0])
axes[1, 0].set_title('Bill vs Tip')

# Dashboard Chart 4
sns.boxplot(x='time', y='total_bill', data=df, ax=axes[1, 1])
axes[1, 1].set_title('Meal Time vs Bill')

plt.tight_layout()
plt.show()

# -----------------------------
# STEP 8: DATA STORYTELLING
# -----------------------------

print("\nDATA INSIGHTS")
print("1. Higher total bills generally result in higher tips.")
print("2. Weekend days show higher customer activity.")
print("3. Dinner time generates larger bills compared to lunch.")
print("4. Group size influences total bill amount.")

# -----------------------------
# STEP 9: SAVE VISUALIZATIONS
# -----------------------------

plt.figure(figsize=(8, 5))
sns.barplot(x='day', y='total_bill', data=df)
plt.title('Average Total Bill by Day')

# Save chart as PNG image
plt.savefig('average_bill_by_day.png')

print("\nVisualization saved successfully!")

# -----------------------------
# STEP 10: CONCLUSION
# -----------------------------

print("\nPROJECT COMPLETED SUCCESSFULLY")
print("This project demonstrates effective data visualization using Python.")
print("You can add this project to your portfolio.")

# ==========================================
# OPTIONAL: TABLEAU IDEAS
# ==========================================
# You can recreate these charts in Tableau:
# 1. Sales Dashboard
# 2. Customer Analytics Dashboard
# 3. Profit Analysis Dashboard
# 4. Interactive KPI Dashboard
# ==========================================

# ==========================================
# REQUIRED INSTALLATION COMMANDS
# ==========================================
# Run these commands in terminal before execution:
# pip install pandas
# pip install numpy
# pip install matplotlib
# pip install seaborn
# ==========================================
