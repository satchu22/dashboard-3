import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Sales Analytics", layout="wide")
st.title("📊 Sales Analytics Dashboard")

df = pd.read_csv("data.csv")
df['revenue'] = df['quantity'] * df['unit_price']

# Sidebar filters
products = st.sidebar.multiselect("Filter by Product", sorted(df['product'].unique()), default=sorted(df['product'].unique()))
regions = st.sidebar.multiselect("Filter by Region", sorted(df['region'].unique()), default=sorted(df['region'].unique()))
df = df[df['product'].isin(products) & df['region'].isin(regions)]

# KPIs
total_rev = df['revenue'].sum()
total_qty = df['quantity'].sum()
avg_price = (df['unit_price'].mean() if len(df)>0 else 0)

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue", f"${total_rev:,.0f}")
col2.metric("Units Sold", f"{total_qty:,}")
col3.metric("Avg Unit Price", f"${avg_price:,.2f}")

# Revenue by Month
rev_by_month = df.groupby('month', as_index=False)['revenue'].sum()
fig1 = px.line(rev_by_month, x='month', y='revenue', title='Revenue by Month')
st.plotly_chart(fig1, use_container_width=True)

# Top Products
rev_by_product = df.groupby('product', as_index=False)['revenue'].sum().sort_values('revenue', ascending=False)
fig2 = px.bar(rev_by_product, x='product', y='revenue', title='Revenue by Product')
st.plotly_chart(fig2, use_container_width=True)

# Revenue by Region
rev_by_region = df.groupby('region', as_index=False)['revenue'].sum()
fig3 = px.pie(rev_by_region, names='region', values='revenue', title='Revenue by Region')
st.plotly_chart(fig3, use_container_width=True)

st.caption("Data is synthetic for demonstration. Replace data.csv with real sales data (month, product, region, quantity, unit_price).")
