import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="E-Commerce Sales & Profitability", page_icon="📊", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("ecommerce_sales.csv", parse_dates=["OrderDate"])
    df["NetSales"] = df["GrossSales"] - df["DiscountAmount"]
    df["ProfitMargin"] = df["Profit"].div(df["NetSales"].where(df["NetSales"] != 0))
    return df

df = load_data()

st.title("E-Commerce Sales & Profitability Analytics")
st.caption("Interactive business intelligence dashboard | Synthetic portfolio dataset | 2023–2025")

# Sidebar filters
st.sidebar.header("Dashboard filters")
min_date, max_date = df["OrderDate"].min().date(), df["OrderDate"].max().date()
date_range = st.sidebar.date_input("Order date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)
regions = st.sidebar.multiselect("Region", sorted(df["Region"].unique()), default=sorted(df["Region"].unique()))
categories = st.sidebar.multiselect("Category", sorted(df["Category"].unique()), default=sorted(df["Category"].unique()))
channels = st.sidebar.multiselect("Sales channel", sorted(df["SalesChannel"].unique()), default=sorted(df["SalesChannel"].unique()))

filtered = df.copy()
if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    filtered = filtered[(filtered["OrderDate"].dt.date >= date_range[0]) & (filtered["OrderDate"].dt.date <= date_range[1])]
filtered = filtered[filtered["Region"].isin(regions) & filtered["Category"].isin(categories) & filtered["SalesChannel"].isin(channels)]

if filtered.empty:
    st.warning("No records match the selected filters. Widen your filters to see results.")
    st.stop()

net_sales = filtered["NetSales"].sum()
profit = filtered["Profit"].sum()
margin = profit / net_sales if net_sales else 0
orders = filtered["OrderID"].nunique()
units = filtered["Quantity"].sum()

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Net Sales", f"${net_sales:,.0f}")
k2.metric("Total Profit", f"${profit:,.0f}")
k3.metric("Profit Margin", f"{margin:.1%}")
k4.metric("Orders", f"{orders:,}")
k5.metric("Units Sold", f"{units:,}")

st.divider()
left, right = st.columns((1.6, 1))
monthly = filtered.assign(Month=filtered["OrderDate"].dt.to_period("M").dt.to_timestamp()).groupby("Month", as_index=False).agg(NetSales=("NetSales","sum"), Profit=("Profit","sum"))
fig_trend = go.Figure()
fig_trend.add_trace(go.Scatter(x=monthly["Month"], y=monthly["NetSales"], mode="lines+markers", name="Net Sales"))
fig_trend.add_trace(go.Scatter(x=monthly["Month"], y=monthly["Profit"], mode="lines+markers", name="Profit"))
fig_trend.update_layout(title="Monthly sales and profit trend", xaxis_title="", yaxis_title="Amount ($)", hovermode="x unified", legend_title="")
left.plotly_chart(fig_trend, use_container_width=True)

cat = filtered.groupby("Category", as_index=False).agg(NetSales=("NetSales","sum"), Profit=("Profit","sum"))
fig_cat = px.bar(cat, x="Category", y=["NetSales","Profit"], barmode="group", title="Sales and profit by category")
fig_cat.update_layout(yaxis_title="Amount ($)", legend_title="")
right.plotly_chart(fig_cat, use_container_width=True)

left, right = st.columns(2)
region = filtered.groupby("Region", as_index=False).agg(NetSales=("NetSales","sum"), Profit=("Profit","sum"))
fig_region = px.bar(region.sort_values("NetSales"), x="NetSales", y="Region", orientation="h", color="Profit", color_continuous_scale="Blues", title="Regional sales performance", hover_data={"Profit":":,.0f","NetSales":":,.0f"})
fig_region.update_layout(xaxis_title="Net sales ($)", yaxis_title="")
left.plotly_chart(fig_region, use_container_width=True)

channel = filtered.groupby("SalesChannel", as_index=False).agg(Orders=("OrderID","nunique"), NetSales=("NetSales","sum"))
fig_channel = px.pie(channel, names="SalesChannel", values="Orders", hole=.55, title="Order mix by sales channel")
right.plotly_chart(fig_channel, use_container_width=True)

st.subheader("Top 10 products by net sales")
top_products = (filtered.groupby("Product", as_index=False)
                .agg(NetSales=("NetSales","sum"), Profit=("Profit","sum"), Units=("Quantity","sum"))
                .sort_values("NetSales", ascending=False).head(10))
fig_top = px.bar(top_products.sort_values("NetSales"), x="NetSales", y="Product", orientation="h", color="Profit", color_continuous_scale="Teal", hover_data={"NetSales":":,.0f","Profit":":,.0f","Units":True})
fig_top.update_layout(xaxis_title="Net sales ($)", yaxis_title="", title="Top 10 products")
st.plotly_chart(fig_top, use_container_width=True)

st.subheader("Discount and profitability")
discount = filtered.groupby("DiscountRate", as_index=False).agg(NetSales=("NetSales","sum"), Profit=("Profit","sum"), Orders=("OrderID","nunique"))
fig_discount = px.scatter(discount, x="DiscountRate", y="Profit", size="Orders", color="NetSales", title="Profit by discount level", hover_data={"NetSales":":,.0f","Orders":True})
fig_discount.update_xaxes(tickformat=".0%")
fig_discount.update_layout(xaxis_title="Discount rate", yaxis_title="Profit ($)")
st.plotly_chart(fig_discount, use_container_width=True)

st.subheader("Filtered transaction data")
display_cols = ["OrderID","OrderDate","CustomerID","Region","State","Category","Product","Quantity","NetSales","Profit","SalesChannel"]
st.dataframe(filtered[display_cols].sort_values("OrderDate", ascending=False), use_container_width=True, hide_index=True)
csv = filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data (CSV)", csv, "filtered_ecommerce_sales.csv", "text/csv")

st.info("Data note: all records are synthetically generated for learning and portfolio demonstration. They do not represent a real retailer.")
