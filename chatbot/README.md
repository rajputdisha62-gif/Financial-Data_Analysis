# Financial Data Analysis & Prediction Chatbot

## 1. Project Overview

This project is developed as part of the BCG Forage GenAI Consulting Virtual Experience.

The project focuses on analyzing financial data extracted from the 10-K annual reports of Microsoft, Apple, and Tesla for the financial years 2023–2025.

A Python-based Financial Analysis Chatbot is developed to retrieve financial information, compare companies, analyze historical trends, and generate experimental future financial estimates using Machine Learning.

## 2. Project Objectives

- Extract and organize financial information.
- Analyze financial performance across multiple years.
- Compare financial metrics between companies.
- Identify historical financial trends.
- Calculate percentage changes.
- Experiment with Machine Learning-based financial predictions.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas | Data loading and manipulation |
| Scikit-learn | Linear Regression model |
| Regular Expressions | Question identification |
| CSV | Financial dataset storage |

## 4. Companies Covered

- Microsoft
- Apple
- Tesla

Financial years:
2023, 2024, 2025.

## 5. Financial Metrics

The chatbot supports:

- Total Revenue
- Net Income
- Total Assets
- Total Liabilities
- Operating Cash Flow

All financial values are represented in millions of USD.

## 6. Chatbot Features

### Financial Data Retrieval
Retrieves financial information based on company, year, and metric.

### Historical Financial Analysis
Compares financial performance across different years.

### Company Comparison
Compares financial metrics between two companies.

### Growth Analysis
Calculates absolute and percentage changes in financial values.

### Future Financial Prediction
Uses Linear Regression to generate experimental estimates for future financial years.

### Conversation Memory
Maintains previously mentioned company, year, and financial metric.

### Error Handling
Handles unsupported metrics, missing information, and unavailable financial data.

### Interactive Chat Interface
Provides a command-line interface for asking financial questions.

## 7. Machine Learning Model

The project uses Linear Regression from Scikit-learn.

The model learns the relationship between historical financial years and financial values.

It can generate experimental estimates for future years.

Important:
The available dataset contains only three annual observations per company (2023–2025). Therefore, future predictions are highly uncertain and should not be treated as reliable financial forecasts.

## 8. Project Structure

```text
Financial-Data_Analysis/
│
├── data/
│   └── processed/
│       └── financial_analysis.csv
│
├── chatbot/
│   └── Financial_chatbot.py
│
├── notebooks/
│
├── README.md
├── test_results.txt
└── requirements.txt
```

## 9. Installation

Install Python 3.

Install the required libraries:

```bash
pip install pandas scikit-learn
```

## 10. How to Run

Open the project directory in VS Code.

Run:

```powershell
python .\chatbot\Financial_chatbot.py
```

## 11. Example Questions

Financial Information:

- What was Microsoft's revenue in 2025?
- What was Apple's net income in 2024?

Historical Analysis:

- Compare Microsoft's revenue in 2023 and 2025.
- Compare Apple's net income in 2023 and 2024.

Company Comparison:

- Compare Microsoft and Apple revenue in 2025.
- Compare Tesla and Microsoft net income in 2024.

Future Prediction:

- Predict Microsoft's revenue for 2027.
- Forecast Apple's net income for 2026.
- Estimate Tesla's revenue for 2027.

## 12. Limitations

- The chatbot supports only Microsoft, Apple, and Tesla.
- Historical data is limited to 2023–2025.
- Future estimates are based on limited observations.
- Linear Regression does not account for market conditions, business risks, or unexpected events.
- The chatbot does not retrieve real-time financial information.

## 13. Future Improvements

- Add more historical financial data.
- Implement additional forecasting models.
- Add financial trend visualizations.
- Improve natural language understanding.
- Develop a web-based chatbot interface.
- Evaluate prediction accuracy using unseen historical data.

## 14. Conclusion

This project demonstrates how Python, financial data analysis, and Machine Learning can be combined to build an interactive financial analysis chatbot.

It provides financial information retrieval, historical comparisons, company comparisons, and experimental future estimates.
```

## 2. Updated test_results.txt

Is file mein hum manual testing document karenge.

FINANCIAL DATA ANALYSIS CHATBOT
TESTING DOCUMENT

Project: BCG Forage - Financial Data Analysis
Language: Python
Libraries: Pandas, Scikit-learn
Dataset: financial_analysis.csv

========================================
1. FINANCIAL DATA RETRIEVAL
========================================

Test Case 1:
Question: What was Microsoft's revenue in 2025?

Expected Result:
Retrieve Microsoft's 2025 total revenue.

Status: Pending

Test Case 2:
Question: What was Apple's net income in 2024?

Expected Result:
Retrieve Apple's 2024 net income.

Status: Pending

Test Case 3:
Question: What were Tesla's total assets in 2025?

Expected Result:
Retrieve Tesla's 2025 total assets.

Status: Pending


========================================
2. HISTORICAL FINANCIAL ANALYSIS
========================================

Test Case 4:
Question: Compare Microsoft's revenue in 2023 and 2025.

Expected Result:
Display both values, absolute change, percentage change, and trend.

Status: Pending

Test Case 5:
Question: Compare Apple's net income in 2023 and 2024.

Expected Result:
Display historical financial comparison.

Status: Pending


========================================
3. COMPANY COMPARISON
========================================

Test Case 6:
Question: Compare Microsoft and Apple revenue in 2025.

Expected Result:
Display both company values and identify the higher value.

Status: Pending

Test Case 7:
Question: Compare Tesla and Microsoft net income in 2024.

Expected Result:
Display company comparison.

Status: Pending


========================================
4. FUTURE FINANCIAL PREDICTION
========================================

Test Case 8:
Question: Predict Microsoft's revenue for 2027.

Expected Result:
Generate an experimental estimate using Linear Regression.

Status: Pending

Test Case 9:
Question: Forecast Apple's net income for 2026.

Expected Result:
Generate an experimental estimate.

Status: Pending

Test Case 10:
Question: Estimate Tesla's revenue for 2027.

Expected Result:
Generate an experimental estimate.

Status: Pending


========================================
5. CONVERSATION MEMORY
========================================

Test Case 11:

Question 1:
What was Microsoft's revenue in 2025?

Question 2:
What about 2024?

Expected Result:
The chatbot should retain the company and metric.

Status: Pending


========================================
6. ERROR HANDLING
========================================

Test Case 12:
Question: What was Google's revenue in 2025?

Expected Result:
Ask the user to mention a supported company.

Status: Pending

Test Case 13:
Question: What was Microsoft's revenue in 2027?

Expected Result:
Inform the user that actual historical data is unavailable.

Status: Pending


========================================
7. COMMAND TESTING
========================================

Test Case 14:
Command: help

Expected Result:
Display available chatbot commands.

Status: Pending

Test Case 15:
Command: reset

Expected Result:
Clear conversation memory.

Status: Pending

Test Case 16:
Command: exit

Expected Result:
Close chatbot successfully.

Status: Pending


========================================
TEST SUMMARY
========================================

Total Test Cases: 16
Passed: Not Verified
Failed: Not Verified
Pending: 16

Note:
Test statuses must be updated after executing
the corresponding test cases.

Future predictions are experimental estimates
and are not verified financial forecasts.
========================================

## 3. Requirements.txt bhi update karo

Project root folder mein `requirements.txt` banao:

```text
pandas
scikit-learn
```

## 4. GitHub par push karna

Terminal mein:

```powershell
git add README.md test_results.txt requirements.txt
git commit -m "Update chatbot documentation and testing"
git push origin main
```

---

### Ab ek important step

Pehle chatbot ke 16 test cases execute karenge. Uske baad `test_results.txt` mein actual Passed/Failed status aur prediction outputs add karenge.

**Mujhe tumhari existing `README.md` aur `test_results.txt` upload kar dena**, taaki main unke existing content ko preserve karke final updates bhi check kar sakun.