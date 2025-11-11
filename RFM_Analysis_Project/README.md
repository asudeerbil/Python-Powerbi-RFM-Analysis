# RFM Customer Segmentation and Behavioral Analysis

This project was executed to segment an e-commerce company's customer base behaviorally and guide marketing strategies. The project demonstrates the full analytical lifecycle, from raw data processing in Python to dynamic reporting in Power BI.

## Project Objectives and Key Features

The analysis scores customers based on **Recency**, **Frequency**, and **Monetary** value metrics (RFM) to segment the customer base.

- **Main Goal:** To understand Customer Lifetime Value (CLV) and identify the most valuable ("Champions") and most critical ("At Risk") customer segments.
- **Data Set:** Superstore Sales Data (2014-2017)
- **Final Output:** Dynamic, interactive Power BI report visualizing customer behavior patterns.

## Technologies Used

| **Data Processing & Analysis** | **Python (Pandas)** | Loading and cleaning raw transactional data (date formatting, encoding fix) and calculating RFM metrics. |
| **Segmentation** | **Python (Pandas `qcut`)** | Dynamically scoring customer value on a 1-5 scale using Quantile-Based Scoring. |
| **Data Modeling & BI** | **Power BI Desktop** | Visualizing the final segmentation data, creating dynamic data models, and setting up the final report. |
| **Custom Metrics** | **DAX (Data Analysis Expressions)** | Creating custom measures (e.g., `[Average Recency]`, `[Total Customers]`) to ensure dynamic calculations based on selected segments. |

## Analytical Workflow

1.  **Data Preprocessing (Python):** Loaded sales data, converted `Order Date` to `datetime` format, and calculated data range.
2.  **RFM Calculation:** R, F, and M metrics were calculated for each unique `Customer ID` using Pandas `groupby().agg()`.
3.  **Dynamic Scoring:** Scores were assigned using `pd.qcut` with reverse sorting for R (Recency) and straight sorting for F and M.
4.  **Segment Assignment:** Customers were categorized into 8 actionable segments (e.g., Champions, At Risk, Hibernating) based on their RFM scores.
5.  **Visualization (Power BI):** The segmented data was loaded into Power BI, where DAX measures were created and visualized using key visuals like the **Scatter Chart** for behavioral mapping.

## Key Findings and Recommended Actions

- **Champions (555):** Visually confirmed in the **Scatter Chart's top-left corner** as the highest-value segment (frequent, recent, large bubble size). **Action:** Reward with exclusivity, not discounts.
- **At Risk (1xx/2xx):** Customers who were once valuable but have dropped off. **Action:** High-priority, personalized reactivation campaigns (e.g., special offers to encourage a return).
- **Data Context:** Analysis is based on 4 years of transactional data, from **January 2014 to December 2017**.
