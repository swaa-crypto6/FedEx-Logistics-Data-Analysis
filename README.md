# FedEx Logistics Data Analysis

## Project Overview

This project focuses on analysing pharmaceutical supply chain and delivery performance using logistics data. The objective is to identify patterns in delivery delays, examine shipment and freight cost characteristics, compare performance across shipment modes, vendors, product groups, and destination countries, and derive meaningful business insights.

The analysis uses Python for data cleaning, feature engineering, exploratory data analysis, and visualisation.

## Problem Statement

Efficient pharmaceutical distribution depends on timely deliveries, effective shipment planning, and cost management. Delays and variations in freight costs can affect supply chain reliability and operational efficiency.

This project explores the available logistics records to understand delivery performance, identify areas requiring further investigation, and support data-driven recommendations for improving logistics operations.

## Dataset Overview

- **Total records:** 10,324
- **Original columns:** 33
- **Columns after feature engineering:** 38
- **Domain:** Pharmaceutical logistics and supply chain management

The dataset contains information relating to shipment modes, vendors, product groups, destination countries, delivery dates, shipment weights, and freight costs.

## Tools and Technologies

- **Python** – Data analysis and processing
- **Pandas** – Data manipulation and cleaning
- **NumPy** – Numerical operations
- **Matplotlib and Seaborn** – Data visualisation
- **Jupyter Notebook / Google Colab** – Analysis environment

## Project Workflow

### 1. Data Understanding

- Inspected the dataset structure, dimensions, data types, and sample records.
- Examined missing values, duplicate records, and unique values.
- Reviewed important categorical and numerical variables.

### 2. Data Cleaning and Preprocessing

- Converted relevant date columns into datetime format.
- Cleaned and converted shipment weight and freight cost values into numeric data types.
- Handled missing values in selected categorical fields by assigning the label `Not Recorded`.
- Preserved original weight and freight cost values in separate reference columns.

### 3. Feature Engineering

Created the following analytical features:

- `Delivery_Delay_Days`: Difference between actual and scheduled delivery dates.
- `Delivery_Status`: Classification of records as Early, On Time, Late, or Unknown.
- `Scheduled_Year`: Year extracted from the scheduled delivery date.

### 4. Exploratory Data Analysis

Conducted 30 visualisations across three analytical categories:

- **Univariate Analysis:** Distribution of individual variables, including delivery status, shipment modes, product groups, and freight costs.
- **Bivariate Analysis:** Relationships between delivery outcomes and shipment characteristics, vendors, countries, weight, and freight costs.
- **Multivariate Analysis:** Combined comparisons involving shipment mode, product group, country, vendor, and year.

## Key Findings

- Approximately 61.26% of records were classified as On Time, 27.26% as Early, and 11.49% as Late.
- Delivery performance varied across shipment modes and destination countries.
- Ocean and Truck shipments showed higher late-delivery percentages than Air shipments in the overall mode comparison.
- SCMS from RDC accounted for the largest share of the available records.
- Vendor-level late-delivery percentages varied, particularly when shipment modes were considered separately.
- Freight costs displayed a right-skewed distribution, indicating substantial variation in recorded costs.
- Shipment weight and freight cost showed varying degrees of positive correlation across shipment modes and product groups.
- Delivery delay and freight cost showed almost no linear correlation in the overall comparison.

## Business Recommendations

- Monitor shipment modes and destination countries with relatively high late-delivery percentages.
- Investigate vendor and shipment-mode combinations that show comparatively higher delays.
- Evaluate freight costs alongside shipment weight, mode, route, and other relevant shipment characteristics.
- Improve the completeness and consistency of logistics records.
- Use median-based comparisons alongside averages to reduce the influence of extreme values.

## Limitations

- Several important fields contain missing values, particularly freight cost and shipment weight.
- Some product groups and vendor-mode combinations have limited observations.
- Each row represents a dataset record; it has not been established that every row corresponds to a distinct physical shipment.
- Country, vendor, and shipment-mode comparisons may be influenced by differences in routes, products, and shipment characteristics.
- Observed correlations and patterns do not establish causation.

## Conclusion

This project demonstrates how data cleaning, feature engineering, exploratory analysis, and visualisation can be applied to pharmaceutical logistics data to examine delivery performance and freight cost patterns.

The analysis provides a structured view of operational trends and highlights areas where further investigation may support better shipment monitoring, logistics planning, and data quality improvements.

### Dataset Information

This project uses the SCMS Delivery History dataset (USAID Supply Chain Shipment Pricing Data).

The original dataset is not included in this repository because its redistribution permissions have not yet been independently confirmed. The dataset should be obtained from its original source.

All analysis, visualisations and findings presented in this project are based on the dataset used during the analysis.

---

*This project was completed as a data analytics portfolio project.*
