
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt 
import seaborn as sns

st.set_page_config(
    page_title="Retail Sales Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("Retail Sales EDA & Insights Dashboard")
st.write("Explore retail sales, profit and regional performance.")

# Load dataset
df = pd.read_csv(
    "data/Sample - Superstore.csv",
    encoding="latin1"
)

# KPI metrics
col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"{df['Sales'].sum():,.2f}")
col2.metric("Total Profit", f"{df['Profit'].sum():,.2f}")
col3.metric("Average Sales", f"{df['Sales'].mean():,.2f}")

st.divider()

# Sales by category
st.subheader("Sales by Category")

category_sales = df.groupby("Category")["Sales"].sum()

fig, ax = plt.subplots()
category_sales.plot(kind="bar", ax=ax)
ax.set_ylabel("Total Sales")
ax.set_xlabel("Category")
st.pyplot(fig)
plt.close(fig)

# Sales by region
st.subheader("Sales by Region")

region_sales = df.groupby("Region")["Sales"].sum()

fig, ax = plt.subplots()
region_sales.plot(kind="bar", color="green", ax=ax)
ax.set_ylabel("Total Sales")
ax.set_xlabel("Region")
st.pyplot(fig)
plt.close(fig)

# Profit distribution
st.subheader("Profit Distribution")

fig, ax = plt.subplots()
sns.histplot(df["Profit"], kde=True, ax=ax)
ax.set_xlabel("Profit")
st.pyplot(fig)
plt.close(fig)

# Sales vs Profit
st.subheader("Sales vs Profit")

fig, ax = plt.subplots()
sns.scatterplot(
    data=df,
    x="Sales",
    y="Profit",
    hue="Category",
    ax=ax
)
st.pyplot(fig)
plt.close(fig)

# Five insights
st.subheader("Five Key Business Insights")

st.write("1. Technology is the highest sales category.")
st.write("2. West is the highest sales region.")
st.write("3. Average sales are 229.86.")
st.write("4. Technology is the most profitable category.")
st.write("5. No missing values or duplicate records were identified.")
