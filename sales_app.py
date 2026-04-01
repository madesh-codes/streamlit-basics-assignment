import streamlit as st
import pandas as pd

st.title("Sales Summary Dashboard")
st.subheader("Filter sales data by category and view the results")

data = {
    "Product": ["Laptop", "Phone", "Tablet", "Chair", "Desk", "Printer"],
    "Category": ["Electronics", "Electronics", "Electronics", "Furniture", "Furniture", "Electronics"],
    "Sales": [1200, 800, 450, 300, 650, 500]
}

df = pd.DataFrame(data)

st.sidebar.title("Filter Options")
selected_category = st.sidebar.selectbox(
    "Select a Category",
    df["Category"].unique()
)

filtered_df = df[df["Category"] == selected_category]

st.write("### Filtered Sales Data")
st.dataframe(filtered_df)

st.write("### Sales Line Chart")
chart_data = filtered_df[["Product", "Sales"]].set_index("Product")
st.line_chart(chart_data)