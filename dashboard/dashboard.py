import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(
page_title="Bike Sharing Dashboard",
layout="wide"
)

@st.cache_data
def load_data():
    BASE_DIR = os.path.dirname(__file__)
    path = os.path.join(BASE_DIR,"main_data.csv")
    return pd.read_csv(path)

df=load_data()

st.title("🚲 Bike Sharing Demand Dashboard")
st.markdown("Interactive explanatory dashboard for bike rental demand.")

st.sidebar.header("Filter")

season=st.sidebar.multiselect(
"Season",
df["season"].unique(),
default=df["season"].unique()
)

day_type=st.sidebar.multiselect(
"Day Type",
df["day_type"].unique(),
default=df["day_type"].unique()
)

filtered=df[
(df["season"].isin(season)) &
(df["day_type"].isin(day_type))
]

# KPI
col1,col2,col3,col4=st.columns(4)

col1.metric(
"Total Rentals",
f"{int(filtered.cnt.sum()):,}"
)

col2.metric(
"Avg Hourly Demand",
round(filtered.cnt.mean(),1)
)

col3.metric(
"Peak Hour",
int(
filtered.groupby("hr")["cnt"]
.mean()
.idxmax()
)
)

col4.metric(
"Highest Demand Season",
filtered.groupby(
"season"
)["cnt"].mean().idxmax()
)

st.divider()

tab1,tab2,tab3=st.tabs([
"Demand Trends",
"Weather Insights",
"Demand Segmentation"
])

with tab1:
    st.subheader("Hourly Demand Pattern")

    hourly=filtered.groupby(
    ["hr","day_type"]
    )["cnt"].mean().reset_index()

    fig,ax=plt.subplots()

    sns.lineplot(
    data=hourly,
    x="hr",
    y="cnt",
    hue="day_type",
    marker="o",
    ax=ax
    )

    st.pyplot(fig)

    st.subheader("Seasonal Heatmap")

    pivot=filtered.pivot_table(
    values="cnt",
    index="hr",
    columns="season",
    aggfunc="mean"
    )

    fig2,ax2=plt.subplots(figsize=(10,6))
    sns.heatmap(
    pivot,
    annot=True,
    fmt=".0f",
    cmap="YlGnBu",
    ax=ax2
    )

    st.pyplot(fig2)

with tab2:
    st.subheader("Demand by Weather")

    fig3,ax3=plt.subplots()

    sns.boxplot(
    data=filtered,
    x="weathersit",
    y="cnt",
    ax=ax3
    )

    st.pyplot(fig3)

with tab3:
    if "demand_segment" in filtered.columns:

        seg=filtered[
        "demand_segment"
        ].value_counts()

        fig4,ax4=plt.subplots()

        seg.plot(
        kind="bar",
        ax=ax4
        )

        st.pyplot(fig4)

st.divider()

st.subheader("Business Insights")

st.success("""
• Fall and clear weather produce highest demand.

• Peak rentals occur during commuting hours.

• Demand segmentation can support redistribution planning.
""")