import streamlit as st
import pandas as pd
import joblib

# load the saved model and its details
data = joblib.load("laptop_model.pkl")
model = data["model"]
columns = data["columns"]
options = data["options"]

st.title("Used Laptop Price Estimator")
st.write("Enter the laptop's specs to get an estimated price.")

# dropdowns
company = st.selectbox("Company", options["Company"])
type_name = st.selectbox("Type", options["TypeName"])
op_sys = st.selectbox("Operating system", options["OpSys"])
cpu_brand = st.selectbox("CPU brand", options["Cpu_Brand"])
cpu_family = st.selectbox("CPU family", options["Cpu_Family"])
gpu_brand = st.selectbox("GPU brand", options["Gpu_Brand"])
gpu_series = st.selectbox("GPU series", options["Gpu_Series"])
storage_type = st.selectbox("Storage type", options["Storage_Type"])

# number inputs
ram = st.number_input("RAM (GB)", 2, 64, 8)
storage = st.number_input("Storage (GB)", 8, 2000, 256)
inches = st.number_input("Screen size (inches)", 10.0, 19.0, 15.6)
weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0)
ghz = st.number_input("CPU speed (GHz)", 0.9, 4.0, 2.5)
width = st.number_input("Resolution width", 1366, 3840, 1920)
height = st.number_input("Resolution height", 768, 2160, 1080)

# tick boxes
touch = st.checkbox("Touchscreen")
ips = st.checkbox("IPS display")

if st.button("Estimate price"):
    # start with one row of zeros, in the same column order as training
    row = pd.DataFrame(0.0, index=[0], columns=columns)

    numbers = {"Ram": ram, "Storage_GB": storage, "Inches": inches, "Weight": weight,
               "Cpu_GHz": ghz, "Res_Width": width, "Res_Height": height,
               "Touchscreen": int(touch), "IPS": int(ips)}
    for name, value in numbers.items():
        row[name] = value

    # one-hot encode the dropdown choices
    choices = {"Company": company, "TypeName": type_name, "OpSys": op_sys,
               "Cpu_Brand": cpu_brand, "Cpu_Family": cpu_family,
               "Gpu_Brand": gpu_brand, "Gpu_Series": gpu_series,
               "Storage_Type": storage_type}
    for name, value in choices.items():
        column = name + "_" + value
        if column in columns:
            row[column] = 1

    price = model.predict(row)[0]
    st.success(f"Estimated price: €{price:,.0f}")