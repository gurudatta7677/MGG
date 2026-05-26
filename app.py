import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# Page config
st.set_page_config(page_title="Mortgage Markets Dashboard", layout="wide")

# Title
st.title("💼 Mortgage Markets Analysis")
st.subheader("Singapore | UAE | India (2013-2024)")

# Create data directly (no CSV needed)
years = [2013, 2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023, 2024]

# Market Depth Data
mortgage_data = {
    'Year': years,
    'Singapore': [46.9, 47.1, 47.3, 47.2, 47.5, 47.6, 47.7, 47.4, 47.1, 47.0, 47.0, 46.9],
    'UAE': [7.4, 7.8, 8.6, 9.2, 10.1, 11.2, 12.5, 13.1, 14.2, 15.0, 15.8, 16.2],
    'India': [5.9, 6.3, 6.8, 7.2, 7.6, 8.0, 8.4, 8.9, 9.5, 10.2, 10.8, 11.1]
}

# NPL Data
npl_data = {
    'Year': years,
    'Singapore': [0.42, 0.38, 0.35, 0.33, 0.32, 0.31, 0.30, 0.29, 0.28, 0.28, 0.28, 0.30],
    'UAE': [5.1, 5.0, 4.8, 7.4, 6.5, 5.8, 4.2, 6.1, 4.8, 4.0, 3.5, 3.0],
    'India': [2.8, 2.6, 2.4, 2.3, 2.2, 2.0, 1.8, 1.9, 1.7, 1.6, 1.5, 1.5]
}

# Key metrics 2024
col1, col2, col3, col4, col5 = st.columns(5)
with col1:
    st.metric("Singapore M/GDP", "46.9%", "Stable")
with col2:
    st.metric("UAE M/GDP", "16.2%", "+119% growth")
with col3:
    st.metric("India M/GDP", "11.1%", "+88% growth")
with col4:
    st.metric("Singapore NPL", "0.3%", "Excellent")
with col5:
    st.metric("UAE NPL", "3.0%", "Improving")

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

# Chart 1: Mortgage to GDP
with col1:
    st.subheader("📊 Market Depth (Mortgage-to-GDP %)")
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=mortgage_data['Year'], y=mortgage_data['Singapore'], 
                              mode='lines+markers', name='Singapore', line=dict(color='#185FA5', width=3)))
    fig1.add_trace(go.Scatter(x=mortgage_data['Year'], y=mortgage_data['UAE'], 
                              mode='lines+markers', name='UAE', line=dict(color='#BA7517', width=3)))
    fig1.add_trace(go.Scatter(x=mortgage_data['Year'], y=mortgage_data['India'], 
                              mode='lines+markers', name='India', line=dict(color='#639922', width=3)))
    fig1.update_layout(hovermode='x unified', height=400, template='plotly_white')
    st.plotly_chart(fig1, use_container_width=True)

# Chart 2: NPL Ratios
with col2:
    st.subheader("📈 Asset Quality (NPL Ratios %)")
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=npl_data['Year'], y=npl_data['Singapore'], 
                              mode='lines+markers', name='Singapore', line=dict(color='#185FA5', width=3)))
    fig2.add_trace(go.Scatter(x=npl_data['Year'], y=npl_data['UAE'], 
                              mode='lines+markers', name='UAE', line=dict(color='#BA7517', width=3)))
    fig2.add_trace(go.Scatter(x=npl_data['Year'], y=npl_data['India'], 
                              mode='lines+markers', name='India', line=dict(color='#639922', width=3)))
    fig2.update_layout(hovermode='x unified', height=400, template='plotly_white')
    st.plotly_chart(fig2, use_container_width=True)

st.markdown("---")

# Regulatory Framework
st.subheader("⚖️ Regulatory Framework Comparison")

regulatory = {
    'Country': ['Singapore', 'UAE', 'India'],
    'LTV Cap': ['75%', '80-85%', '~80% (informal)'],
    'DSTI/DBR': ['55% TDSR', '50-60% DBR', 'None (GAP)'],
    'Risk Level': ['🟢 Low', '🟡 Moderate', '🟡 Emerging']
}

df_regulatory = pd.DataFrame(regulatory)
st.dataframe(df_regulatory, use_container_width=True, hide_index=True)

st.markdown("---")

# Key Findings
st.subheader("💡 Key Research Findings")

col1, col2 = st.columns(2)
with col1:
    st.info("""
    **🏛️ Institutional Maturity Matters**
    
    Singapore's deep market (46.9% M/GDP) works because of public housing, CPF savings, and mature infrastructure.
    """)
    st.info("""
    **⏰ Timing of Regulation Critical**
    
    UAE introduced LTV/DBR caps in 2013 BEFORE boom accelerated. This prevented 2008-style crisis.
    """)

with col2:
    st.info("""
    **📊 Market Depth Disparities**
    
    Singapore 46.9% M/GDP | UAE 16.2% | India 11.1%
    Growth driven by institutional development, not regulation alone.
    """)
    st.info("""
    **🔧 Infrastructure First**
    
    Build institutions before credit expansion. Markets that leapfrog (Dubai 2007) suffer corrections.
    """)

st.markdown("---")
st.write("**Research Project:** 8-Month Comparative Study | **Data Source:** World Bank, IMF, BIS, Central Banks")
