import streamlit as st
import pandas as pd

st.set_page_config(page_title="Home Energy Optimizer", page_icon="⚡")

st.title("Home Energy Consumption Optimizer")

st.write("Select appliances and enter usage hours to estimate electricity bill.")

# -------------------------
# Load appliance dataset
# -------------------------

df = pd.read_excel("Appliances and their power Consumption.xlsx")
# Clean column names
df.columns = df.columns.str.strip()

# Remove kWh text and convert to number
df["Elec Cons phr"] = (
    df["Elec Cons phr"]
    .astype(str)
    .str.replace("kWh", "", regex=False)
    .str.strip()
)

df["Elec Cons phr"] = pd.to_numeric(df["Elec Cons phr"], errors="coerce")

# Remove invalid rows
df = df.dropna(subset=["Elec Cons phr"])

# -------------------------
# Select location
# -------------------------

location = st.selectbox(
    "Select Your State / UT",
    [
        "Andhra Pradesh","Arunachal Pradesh","Assam","Bihar","Chhattisgarh",
        "Goa","Gujarat","Haryana","Himachal Pradesh","Jharkhand","Karnataka",
        "Kerala","Madhya Pradesh","Maharashtra","Manipur","Meghalaya","Mizoram",
        "Nagaland","Odisha","Punjab","Rajasthan","Sikkim","Tamil Nadu","Telangana",
        "Tripura","Uttar Pradesh","Uttarakhand","West Bengal",
        "Andaman & Nicobar","Chandigarh","Dadra & Nagar Haveli and Daman & Diu",
        "Delhi","Jammu & Kashmir","Ladakh","Lakshadweep","Puducherry"
    ]
)

# -------------------------
# Electricity rates
# -------------------------

rates = {
    "Andhra Pradesh":7,"Arunachal Pradesh":6,"Assam":7,"Bihar":8,"Chhattisgarh":7,
    "Goa":7,"Gujarat":7,"Haryana":8,"Himachal Pradesh":6,"Jharkhand":7,
    "Karnataka":8,"Kerala":8,"Madhya Pradesh":7,"Maharashtra":9,"Manipur":7,
    "Meghalaya":7,"Mizoram":6,"Nagaland":6,"Odisha":7,"Punjab":8,
    "Rajasthan":8,"Sikkim":6,"Tamil Nadu":7,"Telangana":8,"Tripura":6,
    "Uttar Pradesh":8,"Uttarakhand":7,"West Bengal":8,"Andaman & Nicobar":9,
    "Chandigarh":7,"Dadra & Nagar Haveli and Daman & Diu":7,"Delhi":6,
    "Jammu & Kashmir":6,"Ladakh":6,"Lakshadweep":9,"Puducherry":7
}

rate = rates[location]

# -------------------------
# Appliance selection
# -------------------------

st.subheader("Select Appliances and Usage Hours")

total_daily_units = 0

for i, row in df.iterrows():

    appliance = row["Appliance Name"]
    power = float(row["Elec Cons phr"])

    col1, col2 = st.columns([2,1])

    with col1:
        selected = st.checkbox(appliance, key=f"check_{i}")

    with col2:
        hours = st.number_input(
            "Hours",
            min_value=0.0,
            max_value=24.0,
            step=0.5,
            key=f"hour_{i}",
            disabled=not selected
        )

    if selected:
        energy = power * hours
        total_daily_units += energy

# -------------------------
# Custom appliance option
# -------------------------

st.subheader("Add Custom Appliance")

custom_name = st.text_input("Appliance Name")

custom_power = st.number_input(
    "Power Consumption per Hour (kWh)",
    min_value=0.0,
    step=0.01
)

custom_hours = st.number_input(
    "Usage Hours",
    min_value=0.0,
    max_value=24.0,
    step=0.5
)

if custom_name and custom_power > 0:
    custom_energy = custom_power * custom_hours
    total_daily_units += custom_energy

# -------------------------
# Prediction
# -------------------------

if st.button("Predict Electricity Bill"):

    monthly_units = total_daily_units * 30
    bill = monthly_units * rate

    st.subheader("Estimated Results")

    st.success(f"Daily Consumption: {round(total_daily_units,2)} kWh")
    st.success(f"Monthly Consumption: {round(monthly_units,2)} kWh")
    st.success(f"Estimated Electricity Bill: ₹{round(bill,2)}")

    st.write(f"Electricity Rate Used: ₹{rate}/unit for {location}")

    st.subheader("Energy Saving Suggestions")

    if monthly_units > 400:
        st.warning("High electricity usage detected. Try reducing appliance usage.")

    elif monthly_units > 300:
        st.info("Installing solar panels could reduce electricity cost.")

    else:
        st.success("Your energy consumption is efficient.")

# -------------------------
# Footer
# -------------------------

st.write("---")

st.caption(
    "Note: Electricity rates vary by state and distribution company. "
    "Rates used here are approximate."
)
