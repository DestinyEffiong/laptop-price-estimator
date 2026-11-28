import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Used Laptop Price Estimator", page_icon="💻")

# portfolio fonts, colours and thin scrollbar
st.html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

.stApp h1, .stApp h2, .stApp h3, .stApp p, .stApp label, .stApp input, .stApp button {
    font-family: 'Inter', sans-serif;
}

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #101010;
}

[data-testid="stCaptionContainer"] p {
    font-family: 'JetBrains Mono', monospace;
    color: #a8a8b0;
}

[data-testid="stMetricValue"] {
    font-family: 'JetBrains Mono', monospace;
    color: #5dcaa5;
}

.stApp button[kind="primary"] p {
    color: #0a0a0a;
    font-weight: 600;
}

* {
    scrollbar-width: auto !important;
    scrollbar-color: auto !important;
}
::-webkit-scrollbar { width: 3px; }
::-webkit-scrollbar-track { background: #0a0a0a; }
::-webkit-scrollbar-thumb { background: #2a2a2a; }
</style>
""")

# load the saved model and its details
data = joblib.load("laptop_model.pkl")
model = data["model"]
columns = data["columns"]
options = data["options"]


# dropdown that starts on a sensible value
def pick(label, key, default):
    return st.selectbox(label, options[key], index=options[key].index(default))


st.html("<h1>💻 Used Laptop <span style='color:#7aa2ff'>Price Estimator</span></h1>")
st.write("Enter the laptop's specs to get an estimated price.")

left, right = st.columns(2)

with left:
    with st.container(border=True):
        st.html("<h3 style='color:#7aa2ff'>Basics</h3>")
        company = pick("Company", "Company", "Dell")
        type_name = pick("Type", "TypeName", "Notebook")
        op_sys = pick("Operating system", "OpSys", "Windows 10")
        weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0)

with right:
    with st.container(border=True):
        st.html("<h3 style='color:#eab676'>Screen</h3>")
        inches = st.number_input("Screen size (inches)", 10.0, 19.0, 15.6)
        resolutions = ["1366x768", "1440x900", "1600x900", "1920x1080", "1920x1200",
                       "2160x1440", "2256x1504", "2304x1440", "2400x1600", "2560x1440",
                       "2560x1600", "2736x1824", "2880x1800", "3200x1800", "3840x2160"]
        resolution = st.selectbox("Resolution", resolutions, index=3)
        touch = st.checkbox("Touchscreen")
        ips = st.checkbox("IPS display")

with st.container(border=True):
    st.html("<h3 style='color:#d4537e'>Performance</h3>")
    col1, col2 = st.columns(2)
    with col1:
        cpu_brand = pick("CPU brand", "Cpu_Brand", "Intel")
        cpu_family = pick("CPU family", "Cpu_Family", "Core i5")
        ghz = st.number_input("CPU speed (GHz)", 0.9, 4.0, 2.5)
        ram = st.number_input("RAM (GB)", 2, 64, 8)
    with col2:
        gpu_brand = pick("GPU brand", "Gpu_Brand", "Intel")
        gpu_series = pick("GPU series", "Gpu_Series", "HD Graphics")
        storage_type = pick("Storage type", "Storage_Type", "SSD")
        storage = st.number_input("Storage (GB)", 8, 2000, 256)

if st.button("Estimate price", type="primary", width="stretch"):
    # start with one row of zeros, in the same column order as training
    row = pd.DataFrame(0.0, index=[0], columns=columns)

    res_width, res_height = resolution.split("x")
    numbers = {"Ram": ram, "Storage_GB": storage, "Inches": inches, "Weight": weight,
               "Cpu_GHz": ghz, "Res_Width": int(res_width), "Res_Height": int(res_height),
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

    # result card
    with st.container(border=True):
        st.metric("Estimated price", f"€{price:,.0f}")
        st.caption(f"{company} · {ram}GB RAM · {storage}GB {storage_type}")