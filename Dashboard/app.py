
from pathlib import Path

import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="FedEx Logistics Dashboard",
    page_icon="📦",
    layout="wide"
)

st.title("📦 FedEx Logistics & Supply Chain Dashboard")
st.markdown(
    "An interactive analysis of shipment performance, "
    "delivery outcomes and freight costs using the "
    "SCMS Delivery History dataset."
)

st.divider()


# ==========================================
# 2. LOAD CLEANED DATA
# ==========================================

@st.cache_data
def load_data(file):
    return pd.read_csv(file)


data_path = Path(__file__).parent.parent / "Dataset" / "fedex_cleaned_data.csv"

df = None

if data_path.exists():
    df = load_data(data_path)
else:
    st.warning(
        "The cleaned dataset was not found at the expected location. "
        "Please upload fedex_cleaned_data.csv below."
    )

    uploaded_file = st.file_uploader(
        "Upload the cleaned CSV dataset",
        type=["csv"]
    )

    if uploaded_file is not None:
        df = load_data(uploaded_file)

if df is None:
    st.stop()


# ==========================================
# 3. DATA PREPARATION
# ==========================================

required_columns = [
    "Shipment Mode",
    "Delivery_Status",
    "Delivery_Delay_Days"
]

missing_columns = [
    col for col in required_columns if col not in df.columns
]

if missing_columns:
    st.error(
        f"Required columns are missing from the dataset: {missing_columns}"
    )
    st.stop()

df["Delivery_Delay_Days"] = pd.to_numeric(
    df["Delivery_Delay_Days"], errors="coerce"
)

if "Freight Cost (USD)" in df.columns:
    df["Freight Cost (USD)"] = pd.to_numeric(
        df["Freight Cost (USD)"], errors="coerce"
    )

if "Weight (Kilograms)" in df.columns:
    df["Weight (Kilograms)"] = pd.to_numeric(
        df["Weight (Kilograms)"], errors="coerce"
    )


# ==========================================
# 4. SIDEBAR FILTERS
# ==========================================

st.sidebar.header("Dashboard Filters")

filtered_df = df.copy()

filter_columns = [
    "Shipment Mode",
    "Product Group",
    "Country"
]

for column in filter_columns:
    if column in filtered_df.columns:
        options = sorted(
            filtered_df[column].dropna().astype(str).unique().tolist()
        )

        selected = st.sidebar.multiselect(
            f"Select {column}",
            options=options,
            default=options
        )

        filtered_df = filtered_df[
            filtered_df[column].astype(str).isin(selected)
        ]

st.sidebar.caption(
    f"Records displayed: {len(filtered_df):,}"
)


# ==========================================
# 5. KEY PERFORMANCE INDICATORS
# ==========================================

st.subheader("Key Performance Indicators")

total_shipments = len(filtered_df)

known_deliveries = filtered_df[
    filtered_df["Delivery_Status"] != "Unknown"
]

total_known = len(known_deliveries)

on_time_count = (
    known_deliveries["Delivery_Status"] == "On Time"
).sum()

early_count = (
    known_deliveries["Delivery_Status"] == "Early"
).sum()

late_count = (
    known_deliveries["Delivery_Status"] == "Late"
).sum()

on_time_pct = (
    on_time_count / total_known * 100 if total_known else 0
)

early_pct = (
    early_count / total_known * 100 if total_known else 0
)

late_pct = (
    late_count / total_known * 100 if total_known else 0
)

avg_delay = filtered_df["Delivery_Delay_Days"].mean()

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Total Shipments", f"{total_shipments:,}")
k2.metric("On-Time Delivery", f"{on_time_pct:.2f}%")
k3.metric("Early Delivery", f"{early_pct:.2f}%")
k4.metric("Late Delivery", f"{late_pct:.2f}%")
k5.metric(
    "Average Delivery Delay",
    f"{avg_delay:.2f} days" if pd.notna(avg_delay) else "N/A"
)

st.caption(
    "Delivery percentages exclude records with an Unknown delivery status."
)

st.divider()


# ==========================================
# 6. DELIVERY PERFORMANCE ANALYSIS
# ==========================================

st.subheader("Delivery Performance Analysis")

col1, col2 = st.columns(2)

status_order = ["Early", "On Time", "Late", "Unknown"]

with col1:
    status_counts = (
        filtered_df["Delivery_Status"]
        .value_counts()
        .reindex(status_order, fill_value=0)
        .reset_index()
    )

    status_counts.columns = ["Delivery Status", "Shipments"]

    fig_status = px.pie(
        status_counts,
        names="Delivery Status",
        values="Shipments",
        title="Distribution of Delivery Status",
        hole=0.45
    )

    st.plotly_chart(fig_status, use_container_width=True)

with col2:
    delay_data = filtered_df.dropna(
        subset=["Delivery_Delay_Days"]
    )

    if not delay_data.empty:
        fig_delay = px.histogram(
            delay_data,
            x="Delivery_Delay_Days",
            nbins=40,
            title="Distribution of Delivery Delay",
            labels={
                "Delivery_Delay_Days": "Delay (Days)"
            }
        )

        st.plotly_chart(fig_delay, use_container_width=True)
    else:
        st.info("No valid delivery-delay data available.")


# ==========================================
# 7. SHIPMENT MODE ANALYSIS
# ==========================================

st.divider()
st.subheader("Shipment Mode Analysis")

mode_data = filtered_df[
    filtered_df["Delivery_Status"] != "Unknown"
].copy()

if not mode_data.empty:
    mode_performance = (
        mode_data.groupby("Shipment Mode")
        .agg(
            Total_Shipments=("Delivery_Status", "count"),
            Late_Shipments=(
                "Delivery_Status",
                lambda x: (x == "Late").sum()
            )
        )
        .reset_index()
    )

    mode_performance["Late_Delivery_Percentage"] = (
        mode_performance["Late_Shipments"]
        / mode_performance["Total_Shipments"] * 100
    )

    fig_mode = px.bar(
        mode_performance.sort_values(
            "Late_Delivery_Percentage",
            ascending=False
        ),
        x="Shipment Mode",
        y="Late_Delivery_Percentage",
        text_auto=".2f",
        title="Late Delivery Percentage by Shipment Mode",
        labels={
            "Late_Delivery_Percentage": "Late Deliveries (%)"
        }
    )

    st.plotly_chart(fig_mode, use_container_width=True)
else:
    st.info("No known delivery-status records available.")


# ==========================================
# 8. FREIGHT COST ANALYSIS
# ==========================================

st.divider()
st.subheader("Freight Cost Analysis")

if "Freight Cost (USD)" in filtered_df.columns:

    freight_data = filtered_df.dropna(
        subset=["Freight Cost (USD)"]
    )

    if not freight_data.empty:

        col3, col4 = st.columns(2)

        with col3:
            fig_freight = px.histogram(
                freight_data,
                x="Freight Cost (USD)",
                nbins=40,
                title="Freight Cost Distribution"
            )

            st.plotly_chart(
                fig_freight,
                use_container_width=True
            )

        with col4:
            if "Shipment Mode" in freight_data.columns:
                median_freight = (
                    freight_data.groupby("Shipment Mode")[
                        "Freight Cost (USD)"
                    ]
                    .median()
                    .reset_index()
                )

                fig_median = px.bar(
                    median_freight,
                    x="Shipment Mode",
                    y="Freight Cost (USD)",
                    title="Median Freight Cost by Shipment Mode",
                    text_auto=".2f"
                )

                st.plotly_chart(
                    fig_median,
                    use_container_width=True
                )

        st.metric(
            "Average Freight Cost (USD)",
            f"${freight_data['Freight Cost (USD)'].mean():,.2f}"
        )

    else:
        st.info("No valid freight-cost records available.")

else:
    st.info("Freight-cost column not found in the dataset.")


# ==========================================
# 9. WEIGHT AND FREIGHT RELATIONSHIP
# ==========================================

st.divider()
st.subheader("Shipment Weight and Freight Relationship")

if (
    "Weight (Kilograms)" in filtered_df.columns
    and "Freight Cost (USD)" in filtered_df.columns
):

    scatter_data = filtered_df.dropna(
        subset=["Weight (Kilograms)", "Freight Cost (USD)"]
    )

    if not scatter_data.empty:

        fig_scatter = px.scatter(
            scatter_data,
            x="Weight (Kilograms)",
            y="Freight Cost (USD)",
            color="Shipment Mode",
            title="Shipment Weight vs Freight Cost",
            opacity=0.65,
            hover_data=["Delivery_Status"]
        )

        st.plotly_chart(
            fig_scatter,
            use_container_width=True
        )

    else:
        st.info("No valid weight and freight-cost pairs available.")

else:
    st.info(
        "Weight or freight-cost columns are not available."
    )


# ==========================================
# 10. DETAILED DATA VIEW
# ==========================================

st.divider()
st.subheader("Shipment Records")

st.dataframe(
    filtered_df,
    use_container_width=True,
    height=350
)

st.download_button(
    label="Download Filtered Data",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="filtered_fedex_shipments.csv",
    mime="text/csv"
)


# ==========================================
# 11. FOOTER
# ==========================================

st.divider()

st.caption(
    "FedEx Logistics Project Case Study | "
    "Dataset: SCMS Delivery History | "
    "Developed using Python, Pandas, Plotly and Streamlit."
)
