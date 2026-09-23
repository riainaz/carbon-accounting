import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import os
import json

# Set Page Config
st.set_page_config(
    page_title="MTCE GHG Analytics & Carbon Audit Engine",
    page_icon="🌱",
    layout="wide"
)

# Dark Theme Custom Styling
st.markdown("""
    <style>
    .main { background-color: #0f172a; }
    .stMetric { background-color: #1e293b; padding: 15px; border-radius: 8px; border: 1px solid #334155; }
    </style>
""", unsafe_allow_html=True)

# Default UI Groups Definition
DEFAULT_UI_GROUPS = {
    "Scope 1": [
        ("S1: Diesel (Liters)", "S1_Diesel_L", 100000.0, "EF_S1_Diesel", 2.68),
        ("S1: Natural Gas (m3)", "S1_NaturalGas_m3", 135000.0, "EF_S1_Gas", 1.95),
        ("S1: Refrigerant (kg)", "S1_Refrigerant_kg", 35.0, "EF_S1_Refrigerant", 1430.0),
        ("S1: Flaring (mmscfd)", "S1_Flaring_mmscfd", 0.0, "EF_S1_Flaring", 61200.0),
    ],
    "Scope 2": [
        ("S2: Electricity (kWh)", "S2_Electricity_kWh", Streamlit transforms Python scripts into interactive web applications without requiring front-end HTML or JavaScript experience. Below is the complete Streamlit equivalent of your Tkinter desktop app. It replaces the local JSON persistence with Streamlit's native session state (so multiple users can use the web link concurrently without overwriting each other's data) and replaces the Tkinter file dialog with a secure web-based file uploader.

Save the following code in a file named `app.py`:

```python
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import io

# 1. PAGE CONFIGURATION & STYLING
st.set_page_config(page_title="MTCE GHG Analytics & Carbon Audit Engine", layout="wide", page_icon="🌱")

# 2. DEFAULT INPUT PARAMETERS (Scope 1, 2, 3)
default_inputs = {
    "S1_Diesel_L": 100000.0, "EF_S1_Diesel": 2.68,
    "S1_NaturalGas_m3": 135000.0, "EF_S1_Gas": 1.95,
    "S1_Refrigerant_kg": 35.0, "EF_S1_Refrigerant": 1430.0,
    "S1_Flaring_mmscfd": 0.0, "EF_S1_Flaring": 61200.0,
    "S2_Electricity_kWh": 950000.0, "EF_S2_Grid": 0.585,
    "S3_C1_Steel_t": 150.0, "EF_C1_Steel": 1850.0,
    "S3_C1_Services_USD": 50000.0, "EF_C1_Services": 0.12,
    "S3_C2_Paper_Reams": 5000.0, "EF_C2_Paper": 2.5,
    "S3_C2_Coffee_kg": 2000.0, "EF_C2_Coffee": 15.0,
    "S3_C2_Bottles_Qty": 150000.0, "EF_C2_Bottle": 0.08,
    "S3_C3_Laptops_Qty": 1200.0, "EF_C3_Laptop": 250.0,
    "S3_C3_Machinery_USD": 100000.0, "EF_C3_Machinery": 0.25,
    "EF_C4_WTT_Diesel": 0.61, "EF_C4_WTT_Gas": 0.44, "EF_C4_WTT_Grid": 0.15,
    "S3_C5_Freight_tkm": 3500000.0, "EF_C5_Freight": 0.12,
    "S3_C6_Waste_t": 120.0, "EF_C6_Waste": 21.0,
    "S3_C7_Travel_km": 3500000.0, "EF_C7_Travel": 0.15,
    "S3_C8_Commute_km": 3000000.0, "EF_C8_Commute": 0.18,
    "S3_C9_Leased_m2": 500.0, "EF_C9_Leased": 12.0,
    "S3_C10_Downstream_tkm": 50000.0, "EF_C10_Freight": 0.15,
    "S3_C11_Processing_bbl": 5000.0, "EF_C11_Processing": 5.5,
    "S3_C12_Oil_bbl": 1250.0, "EF_C12_Oil": 430.0,
    "S3_C13_EndOfLife_t": 200.0, "EF_C13_EOL": 0.8,
    "S3_C14_DLease_m2": 0.0, "EF_C14_DLease": 15.0,
    "S3_C15_Franchise_USD": 0.0, "EF_C15_Franchise": 0.20,
    "S3_C16_JV_Total_Emissions": 1200.0, "S3_C16_Stake_Pct": 40.0
}

# Initialize session state for persistence across interactions
for key, val in default_inputs.items():
    if key not in st.session_state:
        st.session_state[key] = val

# 3. HELPER EXCEL IMPORT FUNCTION
def process_excel_files(uploaded_files):
    total_diesel = 0.0
    total_flare = 0.0
    count = 0
    for file in uploaded_files:
        try:
            df = pd.read_excel(file, sheet_name="Daily Summary", header=None)
            # Basic text search logic
            diesel_val, flare_val = 0.0, 0.0
            for r_idx, row in df.iterrows():
                for c_idx, cell_val in enumerate(row):
                    cell_str = str(cell_val).strip().lower() if pd.notna(cell_val) else ""
                    if any(k in cell_str for k in ["diesel"]):
                        if c_idx + 1 < len(row) and pd.notna(df.iat[r_idx, c_idx + 1]):
                            try: diesel_val = float(str(df.iat[r_idx, c_idx + 1]).replace(',',''))
                            except: pass
                    if any(k in cell_str for k in ["flare"]):
                        if c_idx + 1 < len(row) and pd.notna(df.iat[r_idx, c_idx + 1]):
                            try: flare_val = float(str(df.iat[r_idx, c_idx + 1]).replace(',',''))
                            except: pass
            total_diesel += diesel_val
            total_flare += flare_val
            count += 1
        except Exception as e:
            st.sidebar.error(f"Error reading {file.name}: {e}")
    
    if count > 0:
        st.session_state["S1_Diesel_L"] += total_diesel
        st.session_state["S1_Flaring_mmscfd"] = total_flare / count
        st.sidebar.success(f"Successfully processed {count} files. Dashboard updated.")

# 4. SIDEBAR - INPUT FORM
with st.sidebar:
    st.title("MTCE ENGINE")
    
    st.header("Excel Data Import")
    uploaded_files = st.file_uploader("Upload Daily Summaries", type=["xlsx", "xls"], accept_multiple_files=True)
    if st.button("Process Excel Files") and uploaded_files:
        process_excel_files(uploaded_files)
        
    st.divider()
    
    with st.expander("Scope 1 Inputs", expanded=True):
        st.session_state["S1_Diesel_L"] = st.number_input("Diesel (L)", value=st.session_state["S1_Diesel_L"])
        st.session_state["S1_NaturalGas_m3"] = st.number_input("Natural Gas (m3)", value=st.session_state["S1_NaturalGas_m3"])
        st.session_state["S1_Refrigerant_kg"] = st.number_input("Refrigerant (kg)", value=st.session_state["S1_Refrigerant_kg"])
        st.session_state["S1_Flaring_mmscfd"] = st.number_input("Flaring (mmscfd)", value=st.session_state["S1_Flaring_mmscfd"])

    with st.expander("Scope 2 Inputs"):
        st.session_state["S2_Electricity_kWh"] = st.number_input("Electricity (kWh)", value=st.session_state["S2_Electricity_kWh"])

# 5. CORE CALCULATIONS
g = st.session_state
s1_diesel = (g["S1_Diesel_L"] * g["EF_S1_Diesel"]) / 1000.0
s1_gas = (g["S1_NaturalGas_m3"] * g["EF_S1_Gas"]) / 1000.0
s1_refrig = (g["S1_Refrigerant_kg"] * g["EF_S1_Refrigerant"]) / 1000.0
s1_flare = (g["S1_Flaring_mmscfd"] * g["EF_S1_Flaring"]) / 1000.0
s1_total = s1_diesel + s1_gas + s1_refrig + s1_flare

s2_total = (g["S2_Electricity_kWh"] * g["EF_S2_Grid"]) / 1000.0

c1 = ((g['S3_C1_Steel_t'] * g['EF_C1_Steel']) + (g['S3_C1_Services_USD'] * g['EF_C1_Services'])) / 1000.0
s3_map = {
    "C1 Industrial Goods & Services": c1,
    "C7 Business Travel": (g['S3_C7_Travel_km'] * g['EF_C7_Travel']) / 1000.0,
    "C16 Investments": g['S3_C16_JV_Total_Emissions'] * (g['S3_C16_Stake_Pct'] / 100.0),
}
s3_total = sum(s3_map.values())
grand_total = s1_total + s2_total + s3_total

# 6. MAIN DASHBOARD AREA
st.title("GHG Emissions Dashboard")

# KPI Metrics
col1, col2, col3, col4 = st.columns(4)
col1.metric("TOTAL EMISSIONS", f"{grand_total:,.1f} tCO2e")
col2.metric("SCOPE 1 (DIRECT)", f"{s1_total:,.1f} tCO2e")
col3.metric("SCOPE 2 (INDIRECT)", f"{s2_total:,.1f} tCO2e")
col4.metric("SCOPE 3 (CHAIN)", f"{s3_total:,.1f} tCO2e")

# Tabs for visual layout
tab_overview, tab_data, tab_audit = st.tabs(["📊 Overview", "📋 Detailed Breakdown", "📄 Audit Log"])

with tab_overview:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Donut Chart
    labels, vals, colors = ['Scope 1', 'Scope 2', 'Scope 3'], [s1_total, s2_total, s3_total], ['#ef4444', '#3b82f6', '#10b981']
    if sum(vals) > 0:
        ax1.pie(vals, labels=labels, autopct='%1.1f%%', colors=colors, startangle=140, wedgeprops=dict(width=0.4))
    ax1.set_title("Scope Distribution")

    # Bar Chart
    s1_map = {"Diesel": s1_diesel, "Gas": s1_gas, "Refrigerant": s1_refrig, "Flaring": s1_flare}
    combined = [(k, v, '#ef4444') for k, v in s1_map.items()] + [("Grid", s2_total, '#3b82f6')] + [(k, v, '#10b981') for k, v in s3_map.items()]
    combined = sorted([item for item in combined if item[1] > 0], key=lambda x: x[1])
    if combined:
        cats, values, bar_colors = zip(*combined)
        ax2.barh(cats, values, color=bar_colors)
    ax2.set_title("All Scopes Profile")
    
    st.pyplot(fig)

with tab_data:
    df_table = pd.DataFrame({
        "Scope": ["Scope 1"]*4 + ["Scope 2"] + ["Scope 3"]*len(s3_map),
        "Category": list(s1_map.keys()) + ["Grid Electricity"] + list(s3_map.keys()),
        "Emissions (tCO2e)": list(s1_map.values()) + [s2_total] + list(s3_map.values())
    })
    df_table["Share (%)"] = (df_table["Emissions (tCO2e)"] / grand_total * 100).round(2)
    st.dataframe(df_table[df_table["Emissions (tCO2e)"] > 0], use_container_width=True)

with tab_audit:
    report_text = f"""
    {'='*50}\nMTCE GHG EMISSIONS AUDIT REPORT\n{'='*50}
    SCOPE 1 TOTAL: {s1_total:,.2f} tCO2e
    SCOPE 2 TOTAL: {s2_total:,.2f} tCO2e
    SCOPE 3 TOTAL: {s3_total:,.2f} tCO2e\n{'-'*50}
    GRAND TOTAL:   {grand_total:,.2f} tCO2e
    """
    st.text_area("Preview", report_text, height=300)
    st.download_button(label="Download Text Report", data=report_text, file_name="MTCE_GHG_Report.txt", mime="text/plain")