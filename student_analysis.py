import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("student_performance.csv")

print(df.head())

print("Dataset Shape:", df.shape)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDataset Information:")
df.info()

import pandas as pd
import numpy as np

np.random.seed(42)

n = 500

attendance = np.random.randint(50, 101, n)
study_hours = np.round(np.random.uniform(1, 6, n), 1)
assignment = np.random.randint(40, 101, n)
internal = np.random.randint(35, 101, n)

final_marks = (
    0.25 * attendance
    + 6 * study_hours
    + 0.20 * assignment
    + 0.15 * internal
    + np.random.normal(0, 5, n)
)

final_marks = np.clip(final_marks, 0, 100)

df = pd.DataFrame({
    "Student_ID": range(1, n + 1),
    "Attendance_Percentage": attendance,
    "Study_Hours": study_hours,
    "Assignment_Score": assignment,
    "Internal_Marks": internal,
    "Final_Exam_Marks": np.round(final_marks, 1)
})

df["Grade"] = pd.cut(
    df["Final_Exam_Marks"],
    bins=[-1, 40, 60, 75, 90, 100],
    labels=["F", "C", "B", "A", "O"]
)

df.to_csv("student_performance.csv", index=False)

print(df.head())
print("Dataset Shape:", df.shape)

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nDataset Information:")
df.info()

print("\nMissing Values:")
print(df.isnull().sum())

print("\nStatistical Summary:")
print(df.describe())

print("\nAverage Attendance:")
print(df["Attendance_Percentage"].mean())

print("\nHighest Attendance:")
print(df["Attendance_Percentage"].max())

print("\nLowest Attendance:")
print(df["Attendance_Percentage"].min())

print("\nAverage Final Exam Marks:")
print(df["Final_Exam_Marks"].mean())

correlation = df[
    ["Attendance_Percentage",
     "Study_Hours",
     "Assignment_Score",
     "Internal_Marks",
     "Final_Exam_Marks"]
].corr()

print("\nCorrelation Matrix:")
print(correlation)

print("\nAttendance vs Final Marks:")
print(correlation.loc[
    "Attendance_Percentage",
    "Final_Exam_Marks"
])

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Attendance_Percentage",
    y="Final_Exam_Marks"
)

plt.title("Attendance vs Final Exam Marks")
plt.xlabel("Attendance Percentage")
plt.ylabel("Final Exam Marks")

plt.show()

plt.figure(figsize=(10, 7))

sns.heatmap(
    correlation,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)

plt.title("Student Academic Performance Correlation Heatmap")

plt.show()

print("\nGrade Distribution:")
print(df["Grade"].value_counts())

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Grade",
    order=["O", "A", "B", "C", "F"]
)

plt.title("Student Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")

plt.show()

def attendance_category(value):
    if value >= 85:
        return "High"
    elif value >= 70:
        return "Moderate"
    else:
        return "Low"

df["Attendance_Category"] = df[
    "Attendance_Percentage"
].apply(attendance_category)

print("\nAttendance Category Distribution:")
print(df["Attendance_Category"].value_counts())

print("\nAverage Marks by Attendance Category:")
print(
    df.groupby("Attendance_Category")[
        "Final_Exam_Marks"
    ].mean().round(2)
)

plt.figure(figsize=(8, 5))

sns.barplot(
    data=df,
    x="Attendance_Category",
    y="Final_Exam_Marks",
    order=["Low", "Moderate", "High"],
    hue="Attendance_Category",
    legend=False
)

plt.title("Average Marks by Attendance Category")
plt.xlabel("Attendance Category")
plt.ylabel("Average Final Exam Marks")

plt.show()

print("\nStudy Hours Analysis:")

print("Average Study Hours:")
print(df["Study_Hours"].mean())

print("\nAverage Marks by Study Hours:")

print(
    df.groupby("Study_Hours")["Final_Exam_Marks"]
    .mean()
)

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Study_Hours",
    y="Final_Exam_Marks"
)

plt.title("Study Hours vs Final Exam Marks")
plt.xlabel("Daily Study Hours")
plt.ylabel("Final Exam Marks")

plt.show()

print("\nAssignment Analysis:")

print("Average Assignment Score:")
print(df["Assignment_Score"].mean())

print("\nAssignment vs Final Marks Correlation:")

print(
    df["Assignment_Score"].corr(
        df["Final_Exam_Marks"]
    )
)

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Assignment_Score",
    y="Final_Exam_Marks"
)

plt.title("Assignment Score vs Final Exam Marks")
plt.xlabel("Assignment Score")
plt.ylabel("Final Exam Marks")

plt.show()

print("\nInternal Marks Analysis:")

print("Average Internal Marks:")
print(df["Internal_Marks"].mean())

print("\nInternal vs Final Marks Correlation:")

print(
    df["Internal_Marks"].corr(
        df["Final_Exam_Marks"]
    )
)

plt.figure(figsize=(8, 5))

sns.regplot(
    data=df,
    x="Internal_Marks",
    y="Final_Exam_Marks"
)

plt.title("Internal Marks vs Final Exam Marks")
plt.xlabel("Internal Marks")
plt.ylabel("Final Exam Marks")

plt.show()

print("\nFactor-wise Correlation with Final Marks:")

factors = df[
    ["Attendance_Percentage",
     "Study_Hours",
     "Assignment_Score",
     "Internal_Marks"]
].corrwith(df["Final_Exam_Marks"])

print(factors.sort_values(ascending=False))

print("\nStrongest Correlated Factor:")

print(factors.idxmax())

print("\nHighest Correlation Value:")

print(factors.max())

plt.figure(figsize=(9, 5))

sns.barplot(
    x=factors.values,
    y=factors.index
)

plt.title("Correlation of Academic Factors with Final Marks")
plt.xlabel("Correlation Coefficient")
plt.ylabel("Academic Factors")

plt.axvline(x=0, color="black")

plt.show()

grade_percentage = (
    df["Grade"]
    .value_counts(normalize=True)
    .sort_index() * 100
)

print("\nGrade Distribution Percentage:")
print(grade_percentage.round(2))

plt.figure(figsize=(8, 5))

sns.countplot(
    data=df,
    x="Grade",
    order=["F", "C", "B", "A", "O"]
)

plt.title("Student Grade Distribution")
plt.xlabel("Grade")
plt.ylabel("Number of Students")

plt.show()

print("\n--- FINAL DATA VALIDATION ---")

print("Missing Values:")
print(df.isnull().sum())

print("\nDuplicate Rows:")
print(df.duplicated().sum())

print("\nDataset Shape:")
print(df.shape)

print("\nData Types:")
print(df.dtypes)

print("\nFinal Marks Range:")
print(df["Final_Exam_Marks"].min(),
      "to",
      df["Final_Exam_Marks"].max())

df.to_csv(
    "student_performance_final.csv",
    index=False
)

print("Final dataset exported successfully!")

print("\n========== PROJECT INSIGHTS ==========")

print("1. Average Attendance:",
      round(df["Attendance_Percentage"].mean(), 2), "%")

print("2. Average Final Marks:",
      round(df["Final_Exam_Marks"].mean(), 2))

print("3. Strongest Correlated Factor:",
      factors.idxmax())

print("4. Highest Correlation:",
      round(factors.max(), 3))

print("5. Most Common Grade:",
      df["Grade"].mode()[0])

print("6. Average Study Hours:",
      round(df["Study_Hours"].mean(), 2))