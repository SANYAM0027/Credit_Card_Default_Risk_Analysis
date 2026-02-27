# 💳 Credit Card Default Risk Analysis

![SQL](https://img.shields.io/badge/Language-SQL-blue.svg)
![Database](https://img.shields.io/badge/Database-MySQL-orange.svg)
![Analysis](https://img.shields.io/badge/Focus-Risk_Assessment-red.svg)

## 📌 Project Overview
This project presents a comprehensive credit card default risk analysis using **SQL**. The objective was to identify high-risk customer segments by analyzing demographic attributes, credit exposure, and repayment behavior. 

The analysis simulates a real-world banking risk assessment workflow, demonstrating how structured query language can be used for portfolio risk segmentation and behavioral modeling.

## 🎯 Problem Statement
Financial institutions face significant losses due to credit card defaults. This project addresses the following key business questions:
* What is the overall default rate in the portfolio?
* Which customer segments are most likely to default?
* Does the credit limit influence risk?
* Can repayment behavior predict future defaults?
* How can customers be segmented for a risk-based strategy?

## 📊 Dataset Description
The dataset represents customer-level financial and behavioral information typically used in credit risk modeling.
* **Total Customers:** 30,000
* **Target Variable:** `default_flag` (1 = Default, 0 = No Default)
* **Key Features:**
    * Credit Limit
    * Demographics (Age, Gender, Education, Marital Status)
    * 6 Months Repayment History (`PAY_0` to `PAY_6`)
    * 6 Months Bill & Payment Amounts

## 🛠 Technologies Used
* **MySQL** – Database management & querying
* **SQL** – Data segmentation, feature engineering, and risk analysis
* **Excel (CSV)** – Data preprocessing
* **Git & GitHub** – Version control

---

## 🔍 Key Analyses & Insights

### 1. Overall Portfolio Health
* **Total Default Rate:** 22.12%
* **Insight:** Approximately 1 in 5 customers in the portfolio defaulted.

### 2. Risk by Credit Limit

| Segment | Default Rate |
| :--- | :--- |
| **Low Limit** | 36.07% |
| **Medium Limit** | 24.44% |
| **High Limit** | 15.64% |
* **Insight:** Lower credit limit customers exhibit significantly higher default risk compared to high-limit holders.

### 3. Demographic Risk (Age-Based)
| Age Group | Default Rate |
| :--- | :--- |
| **Young (<30)** | 22.84% |
| **Middle Age (30–50)** | 21.32% |
| **Senior (>50)** | 25.43% |
* **Insight:** Senior customers showed a slightly elevated risk profile.

### 4. Behavioral Risk Modeling
A **Behavioral Risk Score** was engineered using the average repayment delay across 6 months:
$$\text{Avg Repayment Delay} = \frac{\sum_{i=0}^{6} PAY\_i}{6}$$

| Risk Category | Default Rate |
| :--- | :--- |
| **Very High Risk** | 73.70% |
| **High Risk** | 57.37% |
| **Medium Risk** | 37.11% |
| **Low Risk** | 13.81% |
* **Insight:** Repayment history is the strongest predictor of future default.

---

## 📈 Business Impact
This analysis enables data-driven decision-making in:
* **Risk-Based Exposure:** Adjusting limits based on segment risk.
* **Targeted Monitoring:** Implementing early warning systems for "Very High Risk" behavioral segments.
* **Policy Adjustments:** Refining credit approval criteria for low-limit senior applicants.

## 📂 Project Structure
```text
Credit-Card-Risk-Analysis/
│
├── sql/
│   ├── schema.sql            # Table definitions and data import
│   ├── analysis_queries.sql   # Risk segmentation & behavioral modeling queries
│
├── report/
│   └── Credit_Card_Risk_Report.pdf
│
└── README.md
