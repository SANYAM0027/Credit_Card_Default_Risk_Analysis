CREATE DATABASE credit_risk_db;

USE credit_risk_db;

CREATE TABLE credit_card_raw (
    ID INT PRIMARY KEY,
    credit_limit INT,
    sex INT,
    education INT,
    marriage INT,
    age INT,
    pay_0 INT,
    pay_2 INT,
    pay_3 INT,
    pay_4 INT,
    pay_5 INT,
    pay_6 INT,
    bill_amt1 INT,
    bill_amt2 INT,
    bill_amt3 INT,
    bill_amt4 INT,
    bill_amt5 INT,
    bill_amt6 INT,
    pay_amt1 INT,
    pay_amt2 INT,
    pay_amt3 INT,
    pay_amt4 INT,
    pay_amt5 INT,
    pay_amt6 INT,
    default_flag INT
);

SELECT * FROM credit_card_raw;


);

SELECT COUNT(*) FROM credit_card_raw;


SET GLOBAL local_infile = 1;

SHOW VARIABLES LIKE 'local_infile';


-- Understand Default Rate

SELECT 
    default_flag,
    COUNT(*) AS total_customers,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM credit_card_raw), 2) AS percentage
FROM credit_card_raw
GROUP BY default_flag;


-- Default Rate by Credit Limit Segment

SELECT 
    CASE 
        WHEN credit_limit < 50000 THEN 'Low Limit'
        WHEN credit_limit BETWEEN 50000 AND 150000 THEN 'Medium Limit'
        ELSE 'High Limit'
    END AS credit_segment,
    COUNT(*) AS total,
    SUM(default_flag) AS defaulters,
    ROUND(SUM(default_flag) * 100.0 / COUNT(*), 2) AS default_rate
FROM credit_card_raw
GROUP BY credit_segment;

-- Default by Age Group

SELECT 
    CASE 
        WHEN age < 30 THEN 'Young'
        WHEN age BETWEEN 30 AND 50 THEN 'Middle Age'
        ELSE 'Senior'
    END AS age_group,
    COUNT(*) AS total,
    SUM(default_flag) AS defaulters,
    ROUND(SUM(default_flag) * 100.0 / COUNT(*), 2) AS default_rate
FROM credit_card_raw
GROUP BY age_group;

-- Default Rate by Credit Segment + Age Together

SELECT 
    CASE 
        WHEN credit_limit < 50000 THEN 'Low Limit'
        WHEN credit_limit BETWEEN 50000 AND 150000 THEN 'Medium Limit'
        ELSE 'High Limit'
    END AS credit_segment,
    CASE 
        WHEN age < 30 THEN 'Young'
        WHEN age BETWEEN 30 AND 50 THEN 'Middle Age'
        ELSE 'Senior'
    END AS age_group,
    COUNT(*) AS total,
    SUM(default_flag) AS defaulters,
    ROUND(SUM(default_flag) * 100.0 / COUNT(*), 2) AS default_rate
FROM credit_card_raw
GROUP BY credit_segment, age_group
ORDER BY default_rate DESC;


-- Creating risk score category in SQL

SELECT *,
    CASE 
        WHEN default_flag = 1 THEN 'Already Defaulted'
        WHEN pay_0 >= 2 THEN 'High Risk'
        WHEN pay_0 = 1 THEN 'Medium Risk'
        ELSE 'Low Risk'
    END AS risk_category
FROM credit_card_raw
LIMIT 20;

-- Average repayment delay


SELECT 
    ID,
    (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 AS avg_delay
FROM credit_card_raw
LIMIT 20;

-- Turn This Into a Proper Risk Score

SELECT 
    ID,
    ROUND((pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6, 2) AS avg_delay,
    CASE
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 >= 2 THEN 'Very High Risk'
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 >= 1 THEN 'High Risk'
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 > 0 THEN 'Medium Risk'
        ELSE 'Low Risk'
    END AS behavioral_risk
FROM credit_card_raw
LIMIT 20;

SELECT 
    CASE
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 >= 2 THEN 'Very High Risk'
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 >= 1 THEN 'High Risk'
        WHEN (pay_0 + pay_2 + pay_3 + pay_4 + pay_5 + pay_6) / 6 > 0 THEN 'Medium Risk'
        ELSE 'Low Risk'
    END AS behavioral_risk,
    COUNT(*) AS total_customers,
    SUM(default_flag) AS defaulters,
    ROUND(SUM(default_flag) * 100.0 / COUNT(*), 2) AS default_rate
FROM credit_card_raw
GROUP BY behavioral_risk
ORDER BY default_rate DESC;