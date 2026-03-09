import pandas as pd
import streamlit as st
import plotly.express as px

st.set_page_config(page_title="COVID-19 Data visualisation", layout="wide")

# Load Data
@st.cache_data
def load_data():
    df = pd.read_csv("owid-covid-data.csv", parse_dates=['date'])
    df = df[['location', 'date', 'total_cases', 'total_deaths', 'total_vaccinations', 'population']]
    df = df.dropna(subset=['total_cases'])
    return df

df = load_data()


# Sidebar Filters
countries = df['location'].dropna().unique()
default_countries = ['India', 'United States', 'Brazil', 'Germany']
selected_countries = st.sidebar.multiselect("Select Countries", countries, default=default_countries)

# Filtered Data
filtered_df = df[df['location'].isin(selected_countries)]

# Layout
st.title("🌍 COVID-19 Data Visualised Dashboard")

# Metric Cards
latest = df.sort_values('date').groupby('location').tail(1)
top10 = latest.sort_values(by='total_cases', ascending=False).head(10)

col1, col2, col3 = st.columns(3)
with col1:
    st.metric("🌐 Total Countries", len(latest))
with col2:
    st.metric("🦠 Total Global Cases", f"{int(latest['total_cases'].sum()):,}")
with col3:
    st.metric("💉 Total Vaccinations", f"{int(latest['total_vaccinations'].sum(skipna=True)):,}")

# Bar Chart: Top 10 Countries by Total Cases
st.subheader("Top 10 Countries by Total COVID-19 Cases")
fig_bar = px.bar(top10, x='location', y='total_cases', color='location',
                 labels={'total_cases': 'Total Cases', 'location': 'Country'},
                 title="Top 10 Countries with Most Cases")
st.plotly_chart(fig_bar, use_container_width=True)

# Line Chart: Monthly Trends
st.subheader("Monthly COVID-19 Case Trends")
monthly = filtered_df.copy()
monthly['month'] = monthly['date'].dt.to_period('M').dt.to_timestamp()
monthly = monthly.groupby(['month', 'location'])[['total_cases']].max().reset_index()

fig_line = px.line(monthly, x='month', y='total_cases', color='location',
                   markers=True, labels={'total_cases': 'Total Cases', 'month': 'Month'},
                   title="Monthly Total Cases in Selected Countries")
st.plotly_chart(fig_line, use_container_width=True)

# Pie Chart: Vaccination Share
st.subheader("Vaccination Share in Top Countries")
vaccinated = latest.dropna(subset=['total_vaccinations'])
top_vaccinated = vaccinated.sort_values(by='total_vaccinations', ascending=False).head(10)
fig_pie = px.pie(top_vaccinated, names='location', values='total_vaccinations',
                 title="Top 10 Countries by Total Vaccinations")
st.plotly_chart(fig_pie, use_container_width=True)

st.caption("Data Source: Our World in Data (owid-covid-data.csv)")
