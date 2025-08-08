import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
df = pd.read_csv("household_energy.csv")

# Convert timestamp to datetime
df["timestamp"] = pd.to_datetime(df["timestamp"])
df["hour"] = df["timestamp"].dt.hour
df["date"] = df["timestamp"].dt.date

st.set_page_config(page_title="Energy Dashboard", layout="wide")
st.title("⚡ Household Energy Dashboard")

# Sidebar filters
st.sidebar.header("Filter Options")
selected_date = st.sidebar.date_input("Select Date", df["date"].iloc[0])

df_filtered = df[df["date"] == pd.to_datetime(selected_date).date()]

# Key metrics
st.subheader("📊 Energy Summary")
col1, col2, col3 = st.columns(3)
col1.metric("Total Energy Used", f"{df_filtered['energy_consumption'].sum():.2f} kWh")
col2.metric("Avg. Temp (Indoor)", f"{df_filtered['temperature'].mean():.2f} °C")
col3.metric("Avg. Temp (Outdoor)", f"{df_filtered['outside_temperature'].mean():.2f} °C")

# Line plot: Energy vs Hour
st.subheader("🔋 Energy Consumption by Hour")
fig1, ax1 = plt.subplots()
sns.lineplot(data=df_filtered, x="hour", y="energy_consumption", marker="o", ax=ax1)
ax1.set_xlabel("Hour of Day")
ax1.set_ylabel("Energy Consumption (kWh)")
st.pyplot(fig1)

# Bar plot: Device Usage Frequency
st.subheader("🛠 Device Usage")
device_count = df_filtered["device_usage"].value_counts().rename({0: "Off", 1: "On"})
fig2, ax2 = plt.subplots()
sns.barplot(x=device_count.index, y=device_count.values, ax=ax2)
ax2.set_ylabel("Count")
st.pyplot(fig2)











