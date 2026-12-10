import os
import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="Online Retail II Analytics", page_icon="🛍️", layout="wide")
st.title("Online Retail II: Data Mining Dashboard")
st.caption("Market Basket Analysis dengan Apriori dan Customer Segmentation dengan RFM-K-Means")

@st.cache_data
def load_csv(filename):
    if os.path.exists(filename):
        return pd.read_csv(filename)
    return pd.DataFrame()

monthly = load_csv("monthly_summary.csv")
products = load_csv("product_summary.csv")
rules = load_csv("association_rules.csv")
rfm = load_csv("rfm_customer_segments.csv")
profiles = load_csv("cluster_profile.csv")

if monthly.empty or products.empty or rfm.empty:
    st.error("File hasil analisis belum lengkap. Jalankan seluruh tahapan notebook dan ekspor file CSV terlebih dahulu.")
    st.stop()

c1, c2, c3 = st.columns(3)
c1.metric("Jumlah pelanggan tersegmentasi", f"{rfm['Customer ID'].nunique():,}")
c2.metric("Jumlah invoice dalam ringkasan", f"{int(monthly['Invoice_Count'].sum()):,}")
c3.metric("Jumlah aturan asosiasi", f"{len(rules):,}" if not rules.empty else "0")

st.subheader("Tren Nilai Pembelian Bulanan")
fig_month = px.line(monthly, x="YearMonth", y="Revenue", markers=True,
                    title="Total nilai pembelian per bulan")
st.plotly_chart(fig_month, use_container_width=True)

st.subheader("Produk dengan Jumlah Unit Terjual Tertinggi")
top_n = st.slider("Jumlah produk yang ditampilkan", 5, 20, 10)
top_products = products.sort_values("Quantity_Sold", ascending=False).head(top_n)
fig_products = px.bar(top_products.sort_values("Quantity_Sold"),
                      x="Quantity_Sold", y="Description", orientation="h",
                      title=f"Top {top_n} produk berdasarkan unit terjual")
st.plotly_chart(fig_products, use_container_width=True)

st.subheader("Aturan Asosiasi Produk (Apriori)")
if rules.empty:
    st.info("Belum ada aturan asosiasi yang diekspor.")
else:
    min_conf = st.slider("Minimum confidence", 0.0, 1.0, 0.30, 0.05)
    min_lift = st.slider("Minimum lift", 1.0, float(max(2.0, rules["lift"].max())), 1.0, 0.1)
    filtered_rules = rules[
        (rules["confidence"] >= min_conf) & (rules["lift"] >= min_lift)
    ].sort_values(["lift", "confidence"], ascending=False)
    st.write(f"Jumlah aturan yang memenuhi filter: {len(filtered_rules):,}")
    st.dataframe(filtered_rules.head(100), use_container_width=True)

st.subheader("Segmentasi Pelanggan (RFM + K-Means)")
cluster_options = sorted(rfm["Cluster"].dropna().unique().tolist())
selected_cluster = st.selectbox("Pilih cluster", ["Semua"] + cluster_options)
rfm_view = rfm.copy()
if selected_cluster != "Semua":
    rfm_view = rfm_view[rfm_view["Cluster"] == selected_cluster]

fig_cluster = px.scatter(
    rfm_view, x="Recency", y="Monetary", color="Cluster",
    hover_data=["Customer ID", "Frequency"],
    title="Sebaran pelanggan berdasarkan Recency dan Monetary"
)
st.plotly_chart(fig_cluster, use_container_width=True)

if not profiles.empty:
    st.subheader("Profil Cluster")
    st.dataframe(profiles, use_container_width=True)

st.subheader("Data Pelanggan")
st.dataframe(rfm_view.head(500), use_container_width=True)
st.caption("Dashboard ini menyajikan hasil analisis historis. Aturan asosiasi menunjukkan keterkaitan, bukan hubungan sebab-akibat.")
