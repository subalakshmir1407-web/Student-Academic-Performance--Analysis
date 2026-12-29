STUDENT ACADEMIC PERFORMANCE ANALYSIS

1. Introduction

This project analyzes academic performance across 500 simulated student records using Python and Microsoft Power BI.

2. Objectives

- Examine student attendance and study hours.
- Analyze assignment scores and internal marks.
- Understand final examination mark distribution.
- Explore relationships between academic factors and final marks.
- Develop a visual dashboard for presenting insights.

3. Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Microsoft Power BI

4. Dataset Description

The dataset contains 500 simulated student records with the following variables:

- Student ID
- Attendance Percentage
- Study Hours
- Assignment Score
- Internal Marks
- Final Exam Marks
- Grade
- Attendance Category

Data limitation: The dataset is synthetically generated for educational and portfolio purposes. It does not contain actual student records.

5. Methodology

1. Generated the dataset using Python.
2. Inspected the dataset and checked for missing values.
3. Calculated descriptive statistics.
4. Analyzed attendance categories and grade distribution.
5. Calculated correlations between academic factors and final marks.
6. Created visualizations using Python.
7. Imported the final dataset into Power BI.
8. Developed a two-page academic performance dashboard.

6. Key Findings

Metric| Result
Total Students| 500
Average Attendance| 75.41%
Average Final Marks| 64.72
Average Study Hours| 3.55
Most Common Grade| B

Grade Distribution

- F: 1.2%
- C: 33.6%
- B: 46.6%
- A: 17.6%
- O: 1.0%

Correlation Findings

- Study Hours: approximately 0.742
- Assignment Score: approximately 0.316
- Attendance: approximately 0.31

Study hours showed the strongest designed linear association with final marks in this simulated dataset.

7. Dashboard Description

Page 1 – Student Academic Performance

- KPI cards
- Grade distribution donut chart
- Average final marks by attendance category

Page 2 – Academic Factors and Performance Insights

- Correlation comparison bar chart
- Study hours vs final marks scatter chart
- Assignment scores vs final marks scatter chart
- Internal marks vs final marks scatter chart

8. Limitations

The dataset is simulated, and the final marks generation formula intentionally incorporates academic factors. Therefore, the observed correlations are not independent evidence of real-world relationships and cannot establish causation.

9. Conclusion

This project demonstrates the use of Python for data generation and analysis, along with Power BI for interactive visualization. It helped develop practical skills in data preparation, exploratory analysis, correlation analysis, and dashboard creation.

10. Future Scope

- Analyze real, anonymized academic datasets with appropriate permission.
- Add more student performance indicators.
- Develop interactive filters and deeper comparative analysis.