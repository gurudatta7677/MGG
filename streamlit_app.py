import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="Mortgage Markets Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
    <style>
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    }
    .metric-value {
        font-size: 32px;
        font-weight: bold;
        color: #1f77b4;
    }
    .metric-label {
        font-size: 14px;
        color: #666;
        margin-top: 5px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown("""
    <h1 style='text-align: center; color: #1E3A5F;'>
    💼 Mortgage Markets Comparative Analysis
    </h1>
    <p style='text-align: center; color: #6C757D;'>
    Singapore | UAE | India — 2013–2024 Trends & Policy Impact
    </p>
""", unsafe_allow_html=True)

st.markdown("---")

# Load data
@st.cache_data
def load_data():
    mortgage_gdp = pd.read_csv('mortgage_to_gdp.csv')
    npl_ratios = pd.read_csv('npl_ratios.csv')
    household_debt = pd.read_csv('household_debt.csv')
    hpi_growth = pd.read_csv('hpi_growth.csv')
    regulatory = pd.read_csv('regulatory_framework.csv')
    return mortgage_gdp, npl_ratios, household_debt, hpi_growth, regulatory

mortgage_gdp, npl_ratios, household_debt, hpi_growth, regulatory = load_data()

# Sidebar
st.sidebar.title("📊 Dashboard Controls")
selected_countries = st.sidebar.multiselect(
    "Select Countries to Compare:",
    ["Singapore", "UAE", "India"],
    default=["Singapore", "UAE", "India"]
)

st.sidebar.markdown("---")
st.sidebar.info("""
### About This Dashboard
This interactive dashboard presents a comparative analysis of mortgage markets across three countries:
- **Singapore**: Mature, well-regulated market
- **UAE**: Rapid growth with emerging regulations
- **India**: High-growth opportunity with institutional gaps

Data spans 2013-2024 from Tier-1 sources: World Bank, IMF, BIS, Central Banks.
""")

# Key metrics section
st.subheader("📈 Key Metrics (2024)")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    st.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>46.9%</div>
        <div class='metric-label'>Singapore<br>Mortgage-to-GDP</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>16.2%</div>
        <div class='metric-label'>UAE<br>Mortgage-to-GDP</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>11.1%</div>
        <div class='metric-label'>India<br>Mortgage-to-GDP</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>0.3%</div>
        <div class='metric-label'>Singapore<br>NPL Ratio</div>
    </div>
    """, unsafe_allow_html=True)

with col5:
    st.markdown("""
    <div class='metric-card'>
        <div class='metric-value'>3.0%</div>
        <div class='metric-label'>UAE<br>NPL Ratio</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Charts
col1, col2 = st.columns(2)

# Chart 1: Mortgage-to-GDP Trend
with col1:
    st.subheader("📊 Market Depth Evolution (Mortgage-to-GDP %)")
    
    chart_data = mortgage_gdp[['year'] + selected_countries].copy()
    chart_data['year'] = chart_data['year'].astype(str)
    
    fig1 = px.line(
        chart_data,
        x='year',
        y=selected_countries,
        markers=True,
        title="",
        labels={'value': 'Mortgage-to-GDP (%)', 'year': 'Year'},
        color_discrete_map={
            'Singapore': '#185FA5',
            'UAE': '#BA7517',
            'India': '#639922'
        }
    )
    fig1.update_layout(
        hovermode='x unified',
        height=400,
        showlegend=True,
        template='plotly_white'
    )
    st.plotly_chart(fig1, use_container_width=True)

# Chart 2: NPL Ratios (2024)
with col2:
    st.subheader("📈 Asset Quality (Non-Performing Loan Ratios %)")
    
    npl_2024 = npl_ratios[npl_ratios['year'] == 2024][selected_countries].iloc[0]
    
    fig2 = px.bar(
        x=npl_2024.index,
        y=npl_2024.values,
        title="",
        labels={'x': 'Country', 'y': 'NPL Ratio (%)'},
        color=npl_2024.index,
        color_discrete_map={
            'Singapore': '#185FA5',
            'UAE': '#BA7517',
            'India': '#639922'
        }
    )
    fig2.update_layout(
        height=400,
        showlegend=False,
        template='plotly_white'
    )
    st.plotly_chart(fig2, use_container_width=True)

col3, col4 = st.columns(2)

# Chart 3: Household Debt
with col3:
    st.subheader("💰 Household Leverage (Debt-to-Income %)")
    
    chart_data3 = household_debt[['year'] + selected_countries].copy()
    chart_data3['year'] = chart_data3['year'].astype(str)
    
    fig3 = px.area(
        chart_data3,
        x='year',
        y=selected_countries,
        title="",
        labels={'value': 'HH Debt/Income (%)', 'year': 'Year'},
        color_discrete_map={
            'Singapore': '#185FA5',
            'UAE': '#BA7517',
            'India': '#639922'
        }
    )
    fig3.update_layout(
        hovermode='x unified',
        height=400,
        template='plotly_white'
    )
    st.plotly_chart(fig3, use_container_width=True)

# Chart 4: HPI Growth Rate
with col4:
    st.subheader("📊 Housing Price Index Growth (%)")
    
    chart_data4 = hpi_growth[['year'] + selected_countries].copy()
    chart_data4['year'] = chart_data4['year'].astype(str)
    
    fig4 = px.bar(
        chart_data4,
        x='year',
        y=selected_countries,
        barmode='group',
        title="",
        labels={'value': 'HPI Growth (%)', 'year': 'Year'},
        color_discrete_map={
            'Singapore': '#185FA5',
            'UAE': '#BA7517',
            'India': '#639922'
        }
    )
    fig4.update_layout(
        hovermode='x unified',
        height=400,
        template='plotly_white'
    )
    st.plotly_chart(fig4, use_container_width=True)

st.markdown("---")

# Regulatory Framework Table
st.subheader("⚖️ Regulatory Frameworks at a Glance")
st.dataframe(regulatory, use_container_width=True, hide_index=True)

st.markdown("---")

# Key Insights
st.subheader("💡 Key Research Insights")

col_insights1, col_insights2 = st.columns(2)

with col_insights1:
    st.markdown("""
    **🏛️ Institutional Maturity > Regulation Strictness**
    
    Singapore's deep market (46.9% M/GDP) with lowest LTV (75%) works because of 
    public housing, CPF savings, and mature infrastructure. India's shallow market 
    (11.1%) reflects weak institutions, not just loose LTV.
    """)
    
    st.markdown("""
    **⏰ Timing of Regulation Matters**
    
    UAE introduced LTV/DBR caps in 2013 BEFORE the boom accelerated. This allowed 
    them to manage growth and prevented a 2008-style crisis repeat.
    """)

with col_insights2:
    st.markdown("""
    **📊 HPI Volatility = Structural Fragility Indicator**
    
    UAE's 10.8% volatility reveals oil/expatriate sensitivity. Singapore's 4.2% 
    shows policy cushioning. India's 1.1% shows stable fundamentals.
    """)
    
    st.markdown("""
    **🔧 Infrastructure Before Credit Expansion**
    
    Markets that build institutions first (Singapore) achieve self-reinforcing 
    prudent depth. Markets that leapfrog (Dubai 2007) suffer agonizing corrections.
    """)

st.markdown("---")

# Data Export
st.subheader("📥 Download Data")

col_download1, col_download2, col_download3, col_download4, col_download5 = st.columns(5)

with col_download1:
    csv1 = mortgage_gdp.to_csv(index=False)
    st.download_button(
        label="📊 Mortgage-to-GDP",
        data=csv1,
        file_name="mortgage_to_gdp.csv",
        mime="text/csv"
    )

with col_download2:
    csv2 = npl_ratios.to_csv(index=False)
    st.download_button(
        label="📈 NPL Ratios",
        data=csv2,
        file_name="npl_ratios.csv",
        mime="text/csv"
    )

with col_download3:
    csv3 = household_debt.to_csv(index=False)
    st.download_button(
        label="💰 HH Debt",
        data=csv3,
        file_name="household_debt.csv",
        mime="text/csv"
    )

with col_download4:
    csv4 = hpi_growth.to_csv(index=False)
    st.download_button(
        label="📊 HPI Growth",
        data=csv4,
        file_name="hpi_growth.csv",
        mime="text/csv"
    )

with col_download5:
    csv5 = regulatory.to_csv(index=False)
    st.download_button(
        label="⚖️ Regulatory",
        data=csv5,
        file_name="regulatory_framework.csv",
        mime="text/csv"
    )

st.markdown("---")

# Footer
st.markdown("""
    <div style='text-align: center; color: #6C757D; font-size: 12px; margin-top: 30px;'>
    <p><strong>Research:</strong> Comparative Study of Mortgage Markets (Singapore, UAE, India) — 2013–2024</p>
    <p>Data Sources: World Bank, IMF, BIS, Central Banks (MAS, CBUAE, RBI)</p>
    <p>Built with Streamlit | Interactive Dashboard v1.0</p>
    </div>
""", unsafe_allow_html=True)
