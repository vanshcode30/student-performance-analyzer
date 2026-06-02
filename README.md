# 📊 Student Performance Analyzer

A Python-based data analysis project that processes student academic records,
generates statistical reports, and creates visualizations to identify performance trends.

---

## 🛠️ Technologies Used
- **Python 3.x**
- **NumPy** – Statistical calculations (mean, median, std deviation, correlation)
- **Pandas** – Data loading, cleaning, and manipulation
- **Matplotlib** – Charts and visualizations

---

## 📁 Project Structure
```
student_performance_analyzer/
├── main.py                  ← Main program (run this)
├── data/
│   └── students.csv         ← Input: student marks & attendance
├── charts/                  ← Output: PNG chart files
│   ├── subject_averages.png
│   ├── grade_distribution.png
│   ├── top_bottom_students.png
│   ├── attendance_vs_performance.png
│   └── subject_boxplot.png
├── reports/                 ← Output: text report
│   └── performance_report.txt
└── README.md
```

---

## 🚀 How to Run

1. Install dependencies:
   ```
   pip install numpy pandas matplotlib
   ```

2. Run the project:
   ```
   python main.py
   ```

---

## 📌 Features

| Feature | Description |
|---|---|
| Data Loading | Reads student CSV with marks and attendance |
| Preprocessing | Calculates Total, Percentage, Grade, Pass/Fail |
| Statistics | Mean, Median, Std Dev, Min, Max per subject (NumPy) |
| Bar Chart | Average marks per subject |
| Pie Chart | Grade-wise distribution of students |
| Horizontal Bar | Top 5 and Bottom 5 students |
| Scatter Plot | Attendance vs Performance with trend line |
| Box Plot | Score spread per subject |
| Text Report | Full class report saved to file |
| Report Card | Individual student report card in terminal |

---

## 📈 What the Charts Show

- **Subject Averages**: Which subjects students perform best/worst in
- **Grade Distribution**: Overall class performance breakdown
- **Top & Bottom Students**: Identifies toppers and students needing help
- **Attendance vs Performance**: Shows correlation between attendance and marks
- **Box Plot**: Shows score variability and outliers per subject

---

## 💡 Key Learnings
- Data handling with Pandas (read_csv, filtering, groupby)
- Numerical computing with NumPy (polyfit, corrcoef, mean, std)
- Data visualization with Matplotlib (bar, pie, scatter, boxplot)
- File I/O for report generation
- Feature engineering (deriving Grade and Status columns)
