import streamlit as st
import pandas as pd
import numpy as np

# 1. Page Configuration & Title
st.set_page_config(page_title="Starter Dashboard", layout="centered")
st.title("📊 Interactive Data Explorer")
st.write("Adjust the controls in the sidebar to update the chart and data.")

# 2. Sidebar Inputs
st.sidebar.header("Settings")
user_name = st.sidebar.text_input("Your Name", "Guest")
num_points = st.sidebar.slider("Number of Data Points", min_value=10, max_value=100, value=30)
chart_type = st.sidebar.selectbox("Chart Type", ["Line Chart", "Bar Chart"])

# 3. Main Content & Greeting
st.subheader(f"Welcome, {user_name}!")

# Generate sample data based on the slider
data = pd.DataFrame({
    "Day": range(1, num_points + 1),
    "Sales": np.random.randint(50, 200, size=num_points),
    "Expenses": np.random.randint(20, 120, size=num_points)
}).set_index("Day")

# 4. Display Metrics
col1, col2 = st.columns(2)
col1.metric("Total Sales", f"${data['Sales'].sum():,}")
col2.metric("Total Expenses", f"${data['Expenses'].sum():,}")

# 5. Render Chart
if chart_type == "Line Chart":
    st.line_chart(data)
else:
    st.bar_chart(data)

# 6. Toggleable Raw Data Table
if st.checkbox("Show Raw Data"):
    st.dataframe(data, use_container_width=True)
