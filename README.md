# FedEx Logistics and Supply Chain Analysis

## Project Overview

This project focuses on analysing logistics and supply chain delivery performance through shipment, vendor, transportation, delivery, and freight cost data.

The project is framed as a FedEx logistics case study using the **SCMS Delivery History dataset**, which contains shipment records associated with international supply chain operations.

The objective is to identify delivery performance patterns, evaluate shipment modes, examine freight costs, understand vendor and country-level trends, and derive actionable business recommendations using Python, exploratory data analysis, statistical hypothesis testing, and an interactive Streamlit dashboard.

## Project Objectives

- Analyse overall shipment and delivery performance.
- Identify early, on-time, and late delivery patterns.
- Compare delivery performance across shipment modes.
- Examine vendor and country-level delivery trends.
- Analyse freight costs and shipment weight relationships.
- Identify potential factors associated with delivery delays.
- Develop data-driven business recommendations.
- Build an interactive dashboard for exploring shipment performance.

## Dataset Description

The project uses the SCMS Delivery History dataset.

The original dataset contains **10,324 shipment records and 33 original columns**, covering information such as shipment IDs, product groups, vendors, countries, shipment modes, delivery dates, weights, and freight costs.

Two CSV files are included in the `Dataset` folder:

| File | Description |
|---|---|
| `SCMS_Delivery_History_Dataset.csv` | Original, unprocessed dataset |
| `fedex_cleaned_data.csv` | Cleaned and feature-engineered dataset used for analysis and dashboard development |

The cleaned dataset contains 10,324 records and 38 columns.

## Data Cleaning and Preprocessing

The preprocessing stage involved:

- Inspecting dataset structure, data types, and missing values.
- Checking duplicate records and duplicate shipment IDs.
- Converting relevant date columns into datetime format.
- Handling missing categorical values.
- Converting numerical fields into appropriate data types.
- Preserving original values where necessary for auditability.
- Creating engineered features such as `Delivery_Delay_Days`, `Delivery_Status`, and `Scheduled_Year`.

No duplicate rows or duplicate shipment IDs were identified.

## Exploratory Data Analysis

Exploratory Data Analysis was conducted using the Univariate, Bivariate, and Multivariate (UBM) approach.

The notebook contains 30 visualizations covering:

- Shipment and product distributions.
- Delivery status and delivery delays.
- Shipment mode comparisons.
- Vendor and country-level performance.
- Freight cost distributions.
- Shipment weight and freight cost relationships.
- Interactions between multiple logistics variables.

Each visualization is supported by observations and business interpretations.

## Hypothesis Testing

A Chi-Square Test of Independence was conducted to examine whether shipment mode and delivery status are statistically associated.

**Hypotheses:**

- Null Hypothesis (H₀): Delivery status is independent of shipment mode.
- Alternative Hypothesis (H₁): Delivery status is associated with shipment mode.

**Test Results:**

| Metric | Result |
|---|---:|
| Chi-Square Statistic | 1479.675 |
| Degrees of Freedom | 8 |
| P-value | < 0.001 |
| Cramér's V | 0.2677 |
| Significance Level | 0.05 |

The null hypothesis was rejected. The results indicate a statistically significant association between shipment mode and delivery status, with a moderate effect size.

This association does not establish causation.

## Key Findings

- Total shipments analysed: 10,324.
- On-time deliveries: 61.26%.
- Early deliveries: 27.26%.
- Late deliveries: 11.49%.
- Average delivery delay: approximately -6.02 days.
- Ocean and Truck shipments showed higher late-delivery percentages than Air shipments in the analysed data.
- Freight cost and delivery delay showed a very weak linear correlation in the available observations.

## Business Recommendations

- Monitor shipment modes with relatively higher late-delivery rates.
- Improve transportation planning and shipment scheduling.
- Strengthen vendor-level delivery performance monitoring.
- Investigate freight cost variations across shipment modes.
- Improve the completeness of shipment weight and freight cost records.
- Use delivery performance indicators to support logistics planning and operational decisions.

## Interactive Streamlit Dashboard

An interactive dashboard has been developed using Streamlit.

The dashboard provides:

- Shipment overview and KPI indicators.
- Delivery performance analysis.
- Shipment mode analysis.
- Freight cost analysis.
- Shipment weight versus freight cost analysis.
- Interactive filters.
- Detailed shipment records.

The dashboard uses the cleaned dataset for its analysis.

### Running the Dashboard Locally

**1. Open a terminal and navigate to the Dashboard folder:**

```powershell
cd Dashboard
```

**2. Install the required libraries:**

```powershell
py -m pip install -r requirements.txt
```

**3. Run the Streamlit application:**

```powershell
py -m streamlit run app.py
```

**4. Open the local URL displayed in the terminal, usually:**

```text
http://localhost:8501
```

## Technologies and Libraries Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit
- Google Colab
- VS Code
- GitHub

## Project Structure

```text
FedEx_Logistics_Data_Analysis/
│
├── Dataset/
│   ├── SCMS_Delivery_History_Dataset.csv
│   └── fedex_cleaned_data.csv
│
├── Notebook/
│   └── FedEx_Logistics_Data_Analysis.ipynb
│
├── Visualizations/
│   └── Selected EDA Charts
│
├── Documentation/
│   └── FedEx_Logistics_Project_Report
│
├── Presentation/
│   ├── FedEx_Logistics_Data_Analysis_Presentation_Audited.pptx
│   └── FedEx_Logistics_Data_Analysis_Presentation_Audited.pdf
│
├── Dashboard/
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```


## Limitations

- Some shipment records have missing weight and freight cost information.
- Certain shipment dates are unavailable or incomplete.
- The analysis identifies statistical associations and patterns, not causal relationships.
- The findings are limited to the available dataset and should not automatically be interpreted as verified current FedEx operational performance.

## Conclusion

This project demonstrates an end-to-end data analytics workflow, covering data cleaning, exploratory analysis, visualization, statistical hypothesis testing, business interpretation, and interactive dashboard development.

The analysis provides insights into shipment delivery performance, transportation modes, vendor trends, and freight costs, supporting more informed logistics and supply chain decision-making.


## Video Presentation

Watch the FedEx Logistics and Supply Chain Analysis Presentation
https://youtu.be/3e6FF0hUyCA
