# Exploratory Data Analysis (EDA)

## Overview
This project performs Exploratory Data Analysis (EDA) on a dataset using Python. The goal is to understand the structure of the data, identify patterns and trends, detect anomalies, and evaluate data quality before further analysis or modeling.

## Objectives
- Explore the dataset structure and variables.
- Identify data types and missing values.
- Detect duplicate records.
- Generate summary statistics.
- Visualize distributions and relationships.
- Detect outliers and anomalies.
- Analyze correlations between variables.
- Perform basic hypothesis testing.
- Identify data quality issues.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- SciPy

## Dataset
The dataset used for this project is:

- `books_dataset.csv`
  or
- `complete_books_dataset.csv`

The dataset contains information about books, including title, price, rating, and availability.

## Project Structure

```text
EDA_Project/
│
├── exploratory_data_analysis.py
├── books_dataset.csv
├── README.md
└── screenshots/
```

## Installation

Install the required libraries:

```bash
pip install pandas numpy matplotlib seaborn scipy
```

## Running the Project

Execute the Python script:

```bash
python3 exploratory_data_analysis.py
```

## Analysis Performed

### 1. Data Structure Analysis
- Dataset dimensions
- Column names
- Data types
- Dataset information

### 2. Data Quality Checks
- Missing values detection
- Duplicate records detection
- Unique value analysis

### 3. Statistical Analysis
- Descriptive statistics
- Numerical and categorical feature analysis

### 4. Data Visualization
- Missing Values Heatmap
- Histograms
- Count Plots
- Correlation Heatmap
- Boxplots
- Pairplots

### 5. Outlier Detection
- IQR (Interquartile Range) Method
- Boxplot Visualization

### 6. Hypothesis Testing
- Independent T-Test (where applicable)

## Results
The analysis provides:
- Dataset overview
- Missing value assessment
- Correlation analysis
- Outlier detection
- Data quality insights
- Visual representations of trends and patterns

## Output
The program generates:
- Terminal-based analysis reports
- Multiple visualization windows
- Statistical summaries
- Correlation matrices

## Conclusion
Exploratory Data Analysis helps in understanding the dataset before applying machine learning or advanced analytics techniques. The insights obtained from EDA support better decision-making and data preprocessing.

## Author
Akshitha Uppu

## Internship
CodeAlpha – Data Analytics Internship