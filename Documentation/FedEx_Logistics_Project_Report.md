# FedEx Logistics Data Analysis
## Project Report

### 1. Executive Summary

This project examines pharmaceutical logistics and supply chain performance using a dataset containing 10,324 records. The analysis focuses on delivery timeliness, shipment characteristics, vendor performance, destination-country patterns, and freight costs.

Using Python, the project applies data cleaning, preprocessing, feature engineering, and exploratory data analysis to identify operational patterns and areas that may require further investigation.

A total of 30 visualisations were developed to examine individual variables, relationships between variables, and combinations of multiple operational factors. The findings provide insights into delivery outcomes, shipment-mode differences, freight cost patterns, and potential opportunities for improving logistics monitoring.

### 2. Business Problem

Pharmaceutical supply chains require reliable transportation and timely delivery to ensure that products reach their intended destinations efficiently.

Variations in delivery performance, shipment modes, vendor operations, destination conditions, and freight costs can create operational challenges.

The project addresses the following central question:

**What patterns in pharmaceutical logistics data can help identify delivery-performance issues and opportunities for better shipment and cost management?**

### 3. Project Objectives

The primary objectives were to:

- Examine overall delivery performance and identify the distribution of Early, On Time, and Late records.
- Compare delivery outcomes across shipment modes and product groups.
- Analyse vendor-wise and country-wise delivery patterns.
- Examine changes in delivery performance across scheduled years.
- Investigate shipment weight and freight cost distributions.
- Explore relationships between delivery delays, shipment characteristics, and freight costs.
- Develop practical recommendations based on the observed patterns.

### 4. Dataset Description

The dataset contains 10,324 records and 33 original columns related to pharmaceutical logistics operations.

Important information includes:

- Shipment identification and purchase/order references.
- Vendor and destination-country details.
- Product groups and dosage information.
- Shipment modes.
- Scheduled and actual delivery dates.
- Shipment weight.
- Freight cost.

The dataset was retained at its original record level throughout the analysis. A unique row identifier does not necessarily establish that each record represents a distinct physical shipment.

### 5. Tools and Technologies

| Tool / Library | Application |
|---|---|
| Python | Analytical programming |
| Pandas | Data manipulation and preprocessing |
| NumPy | Numerical operations |
| Matplotlib | Data visualisation |
| Seaborn | Statistical visualisation |
| Google Colab / Jupyter Notebook | Analysis environment |

### 6. Data Cleaning and Preprocessing

The initial dataset was inspected to understand its dimensions, structure, data types, missing values, and categorical distributions.

The following preprocessing operations were performed:

1. Examined the dataset for missing values, repeated records, and inconsistencies.
2. Converted five relevant date columns into datetime format using mixed-format parsing.
3. Cleaned Weight and Freight Cost values by removing formatting characters such as commas and currency symbols before numeric conversion.
4. Preserved original Weight and Freight Cost values in separate reference columns.
5. Replaced missing values in Dosage and Shipment Mode with the category `Not Recorded`.
6. Retained the original number of records during preprocessing.

After these operations, the working dataset contained 10,324 records and 38 columns.

### 7. Feature Engineering

Three analytical features were developed.

**Delivery_Delay_Days**

Calculated as:

Actual Delivery Date − Scheduled Delivery Date

Negative values indicate early delivery, zero indicates delivery on the scheduled date, and positive values indicate delayed delivery.

**Delivery_Status**

Categorised records into:

- Early
- On Time
- Late
- Unknown

**Scheduled_Year**

Extracted from the Scheduled Delivery Date to enable year-wise comparisons.

Validation checks were conducted to examine the resulting date fields, delivery-status classifications, and calculated delay values.

### 8. Exploratory Data Analysis

The exploratory analysis consisted of 30 visualisations divided into three categories.

**8.1 Univariate Analysis**

Examined individual variables, including:

- Delivery status.
- Shipment mode.
- Product group.
- Freight cost distribution.
- Shipment weight distribution.

**8.2 Bivariate Analysis**

Explored relationships between pairs of variables, including:

- Delivery outcomes and shipment modes.
- Delivery outcomes and product groups.
- Average and median delivery delays.
- Vendor-wise and country-wise performance.
- Shipment weight and freight cost.
- Delivery delay and freight cost.

**8.3 Multivariate Analysis**

Examined combined operational factors through comparisons involving:

- Shipment mode and product group.
- Country and shipment mode.
- Vendor and shipment mode.
- Scheduled year and product group.
- Freight cost, shipment weight, and product group.

This approach helped identify patterns that may not be apparent when examining individual variables separately.

### 9. Key Findings

**9.1 Overall Delivery Performance**

The delivery-status distribution was:

| Delivery Status | Records | Percentage |
|---|---:|---:|
| On Time | 6,324 | 61.26% |
| Early | 2,814 | 27.26% |
| Late | 1,186 | 11.49% |

The majority of records were classified as On Time, while approximately 11.49% were classified as Late.

**9.2 Shipment Mode Performance**

Ocean and Truck shipments recorded higher late-delivery percentages than Air shipments in the overall comparison.

This indicates that shipment mode is a useful dimension for monitoring delivery performance. However, differences in routes, destinations, products, and shipment characteristics may also influence the observed results.

**9.3 Country-wise Performance**

Delivery outcomes varied considerably across destination countries.

Among the countries examined, Mozambique recorded a relatively high late-delivery percentage of 18.38%, while Vietnam recorded an on-time percentage of 96.80% and a late-delivery percentage of 0.87%.

These differences highlight the importance of examining country-level logistics performance.

**9.4 Vendor Performance**

SCMS from RDC accounted for approximately 52.34% of the available records, making it the largest contributor by record volume.

Late-delivery percentages varied across vendors and shipment-mode combinations. These differences should be investigated alongside shipment routes, product groups, and other operational factors rather than interpreted as direct evidence of vendor performance or responsibility.

**9.5 Freight Cost and Shipment Weight**

Freight cost showed a right-skewed distribution, indicating substantial variation and the presence of relatively high-cost observations.

The relationship between shipment weight and freight cost varied across shipment modes and product groups. Some combinations showed stronger positive correlations than others.

The overall relationship between delivery delay and freight cost was very weak, with a correlation of approximately -0.037.

### 10. Business Recommendations

Based on the observed patterns, the following actions may be considered:

1. **Monitor shipment modes:** Review Ocean and Truck delivery performance to identify recurring operational issues.
2. **Strengthen country-level monitoring:** Investigate destination countries with relatively high late-delivery percentages.
3. **Review vendor-mode combinations:** Examine combinations with higher late-delivery rates while accounting for shipment characteristics.
4. **Improve freight cost monitoring:** Compare freight expenditure alongside shipment weight, mode, route, and product group.
5. **Improve data quality:** Address missing and inconsistently recorded logistics information to support more reliable reporting.
6. **Use multiple performance measures:** Consider both average and median delivery delays to avoid relying exclusively on averages influenced by extreme observations.

### 11. Limitations

The analysis is subject to several limitations:

- Freight Cost contains approximately 39.97% missing values.
- Weight contains approximately 38.28% missing values.
- Insurance contains approximately 2.78% missing values.
- PO Sent to Vendor Date contains approximately 55.52% missing values.
- PQ First Sent to Client Date contains approximately 25.97% missing values.
- Certain product groups and vendor-mode combinations have relatively small sample sizes.
- The dataset's row-level records have not been verified as distinct physical shipments.
- Observed country-wise and vendor-wise differences may be influenced by other operational variables.
- Correlation indicates association, not causation.

Consequently, the findings should be interpreted as exploratory observations rather than definitive explanations of operational performance.

### 12. Conclusion

This project demonstrates the application of Python-based data analytics to pharmaceutical logistics and supply chain data.

Through systematic preprocessing, feature engineering, and exploratory visualisation, the analysis identified patterns in delivery outcomes, shipment modes, vendor and country performance, shipment weights, and freight costs.

The findings provide a foundation for further investigation into delivery reliability, cost management, and logistics data quality.

Overall, the project highlights how structured data analysis can transform operational records into meaningful insights that support informed business decision-making.

---

**Project:** FedEx Logistics Data Analysis  
**Domain:** Pharmaceutical Supply Chain and Logistics  
**Analysis Environment:** Python / Google Colab  
**Visualisations:** 30  
**Dataset Records:** 10,324