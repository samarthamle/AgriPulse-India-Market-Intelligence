
import streamlit as st
import requests
import pandas as pd


# =========================================
# 1. APPLICATION CONFIGURATION
# =========================================

st.set_page_config(
    page_title="AgriPulse India",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="expanded"
)

try:
    API_URL = st.secrets["API_URL"].rstrip("/")
except Exception:
    API_URL = "http://127.0.0.1:8000"


# =========================================
# 2. PROFESSIONAL CSS THEME
# =========================================

st.markdown("""
<style>

/* Application background and main content */
.stApp {
    background-color: #F4F7FB;
}

[data-testid="stMain"] {
    background-color: #F4F7FB;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
}

/* Main content typography */
[data-testid="stMain"] h1,
[data-testid="stMain"] h2,
[data-testid="stMain"] h3,
[data-testid="stMain"] h4 {
    color: #142D4E !important;
    font-weight: 700 !important;
}

[data-testid="stMain"] p,
[data-testid="stMain"] li,
[data-testid="stMain"] label,
[data-testid="stMain"] .stMarkdown {
    color: #263238 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #142D4E;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 15px;
    padding-top: 5px;
    padding-bottom: 5px;
}

/* KPI cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #DCE5EF;
    box-shadow: 0 2px 8px rgba(20, 45, 78, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #142D4E !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE5EF;
    border-radius: 8px;
}

/* Buttons */
.stButton > button {
    background-color: #142D4E;
    color: #FFFFFF !important;
    border: 1px solid #142D4E;
    border-radius: 8px;
    font-weight: 600;
}

.stButton > button:hover {
    background-color: #1D426D;
    border-color: #1D426D;
    color: #FFFFFF !important;
}

/* Fix alert message visibility */
[data-testid="stAlert"],
[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #FFFFFF !important;
}


/* About page content cards */
.about-card {
    background-color: #FFFFFF;
    color: #263238 !important;
    padding: 22px 24px;
    border: 1px solid #DCE5EF;
    border-radius: 12px;
    margin: 10px 0 18px 0;
    line-height: 1.7;
}

.about-card h3 {
    color: #142D4E !important;
    margin-top: 0;
}

.about-card p,
.about-card li {
    color: #263238 !important;
    line-height: 1.75;
}

.about-card ul {
    padding-left: 1.4rem;
}

/* Architecture card */
.architecture-card {
    width: 100%;
    box-sizing: border-box;
    background-color: #EAF1F8;
    border: 1px solid #D5E1ED;
    border-radius: 12px;
    padding: 22px;
    margin: 10px 0 18px 0;
    overflow-x: auto;
}

.architecture-card h3 {
    color: #142D4E !important;
}

.architecture-card pre {
    color: #142D4E !important;
    background-color: transparent !important;
    font-size: 14px;
    line-height: 1.5;
    white-space: pre;
    margin: 0;
}

/* Vision card */
.vision-card {
    background-color: #142D4E;
    border-radius: 12px;
    padding: 24px;
    margin: 12px 0 18px 0;
}

.vision-card h3,
.vision-card p {
    color: #FFFFFF !important;
}

.vision-card p {
    line-height: 1.75;
}

/* Footer */
.app-footer {
    text-align: center;
    color: #64748B !important;
    padding: 18px 8px;
    border-top: 1px solid #DCE5EF;
    margin-top: 28px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# =========================================
# 3. API HELPER FUNCTION
# =========================================

def fetch_data(endpoint, params=None):

    try:

        response = requests.get(
            f"{API_URL}{endpoint}",
            params=params,
            timeout=15
        )

        response.raise_for_status()

        return response.json()

    except requests.exceptions.RequestException as error:

        st.error(f"API Error: {error}")

        return None


# =========================================
# 4. SIDEBAR
# =========================================

st.sidebar.title("🌾 AgriPulse India")

st.sidebar.caption(
    "Agricultural Market Intelligence Platform"
)

st.sidebar.divider()

st.sidebar.subheader("Project Information")

st.sidebar.write("📊 Data Analytics")
st.sidebar.write("🗄️ MySQL Database")
st.sidebar.write("⚡ FastAPI Backend")
st.sidebar.write("🌐 Streamlit Frontend")
st.sidebar.write("📈 Power BI Dashboard")

st.sidebar.divider()

st.sidebar.subheader("Data Information")

st.sidebar.info(
    "Source: AGMARKNET\n\n"
    "Latest available data: 09 December 2026\n\n"
    "Total Records: 17,563"
)

st.sidebar.divider()

st.sidebar.caption(
    "End-to-End Data Analytics Capstone Project"
)

st.sidebar.divider()

st.sidebar.subheader("Navigation")

selected_page = st.sidebar.radio(
    "Go to",
    [
        "🏠 Dashboard",
        "🔍 Commodity Explorer",
        "📊 Market Analysis",
        "ℹ️ About Project"
    ]
)


# =========================================
# 5. COMMON HEADER
# =========================================

st.title("🌾 AgriPulse India")

st.caption(
    "Turning Agricultural Market Data into Actionable Intelligence."
)

st.divider()


# =========================================
# 6. DASHBOARD PAGE
# =========================================

if selected_page == "🏠 Dashboard":

    st.subheader(
        "Agricultural Market Intelligence & Price Analytics"
    )

    st.header("🔌 API Connection")

    health_data = fetch_data("/health")

    if health_data is not None:

        st.success("API Connected Successfully!")

    else:

        st.error(
            "Cannot connect to FastAPI. "
            "Please check whether the API server is running."
        )

    st.divider()

    st.header("📊 AgriPulse Market Overview")

    commodity_data = fetch_data("/commodities")

    market_data = fetch_data("/markets")

    if commodity_data is not None:

        total_commodities = len(commodity_data)

        total_markets = (
            len({
                item.get("market")
                for item in market_data
                if item.get("market")
            })
            if market_data is not None else 0
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Records",
            "17,563"
        )

        col2.metric(
            "Total Commodities",
            total_commodities
        )

        col3.metric(
            "Total Markets",
            f"{total_markets:,}"
        )

        col4.metric(
            "API Status",
            "Connected" if health_data is not None else "Offline"
        )

        st.divider()

        st.subheader("Commodity Summary")

        st.dataframe(
            commodity_data,
            use_container_width=True,
            hide_index=True
        )

    # TOP 10 EXPENSIVE COMMODITIES

    st.divider()

    st.header("🏆 Top 10 Expensive Commodities")

    expensive_data = fetch_data(
        "/analytics/top-10-expensive-commodities"
    )

    if expensive_data is not None:

        if len(expensive_data) > 0:

            expensive_df = pd.DataFrame(expensive_data)

            st.dataframe(
                expensive_df,
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info("No expensive commodity data available.")

    # STATE-WISE PRICE COMPARISON

    st.divider()

    st.header("🇮🇳 State-wise Price Comparison")

    state_data = fetch_data(
        "/analytics/state-price-comparison"
    )

    if state_data is not None:

        st.dataframe(
            state_data,
            use_container_width=True,
            hide_index=True
        )


# =========================================
# 7. COMMODITY EXPLORER PAGE
# =========================================

elif selected_page == "🔍 Commodity Explorer":

    st.header("🔍 Commodity Explorer")

    st.write(
        "Explore agricultural commodity prices across Indian markets."
    )

    commodity_data = fetch_data("/commodities")

    state_data = fetch_data(
        "/analytics/state-price-comparison"
    )

    if commodity_data is not None and len(commodity_data) > 0:

        commodity_list = sorted([
            item["commodity"]
            for item in commodity_data
        ])

        state_list = ["All States"]

        if state_data is not None:

            state_list += sorted([
                item["state"]
                for item in state_data
                if item.get("state")
            ])

        col1, col2 = st.columns(2)

        with col1:

            selected_commodity = st.selectbox(
                "Select Commodity",
                commodity_list
            )

        with col2:

            selected_state = st.selectbox(
                "Select State",
                state_list
            )

        selected_prices = fetch_data(
            "/prices",
            params={
                "commodity": selected_commodity,
                "state": (
                    None
                    if selected_state == "All States"
                    else selected_state
                )
            }
        )

        if selected_prices is not None:

            if len(selected_prices) > 0:

                price_df = pd.DataFrame(selected_prices)

                st.divider()

                st.subheader(
                    f"Price Details: {selected_commodity}"
                )

                # KPI CARDS

                col1, col2, col3 = st.columns(3)

                col1.metric(
                    "Average Modal Price",
                    f"₹{price_df['modal_price'].mean():,.2f}"
                )

                col2.metric(
                    "Minimum Modal Price",
                    f"₹{price_df['modal_price'].min():,.2f}"
                )

                col3.metric(
                    "Maximum Modal Price",
                    f"₹{price_df['modal_price'].max():,.2f}"
                )

                st.divider()

                st.subheader("Market Price Records")

                st.dataframe(
                    price_df,
                    use_container_width=True,
                    hide_index=True
                )

                # MARKET-WISE PRICE CHART

                st.divider()

                st.subheader(
                    "📊 Market-wise Modal Price Chart"
                )

                chart_data = (
                    price_df.groupby(
                        ["state", "market"]
                    )["modal_price"]
                    .mean()
                    .reset_index()
                )

                chart_data["Market"] = (
                    chart_data["market"]
                    + " - "
                    + chart_data["state"]
                )

                chart_data = chart_data.sort_values(
                    "modal_price",
                    ascending=False
                ).head(10)

                chart_data = chart_data.set_index("Market")

                st.bar_chart(
                    chart_data["modal_price"]
                )

            else:

                st.warning(
                    "No market price records found for this selection."
                )


# =========================================
# 8. MARKET ANALYSIS PAGE
# =========================================

elif selected_page == "📊 Market Analysis":

    st.header("📊 Agricultural Market Analysis")

    st.write(
        "Compare agricultural market prices and explore "
        "state-wise market performance."
    )

    # STATE-WISE ANALYSIS

    st.subheader("🇮🇳 State-wise Price Comparison")

    state_data = fetch_data(
        "/analytics/state-price-comparison"
    )

    if state_data is not None and len(state_data) > 0:

        state_df = pd.DataFrame(state_data)

        st.dataframe(
            state_df,
            use_container_width=True,
            hide_index=True
        )

        price_columns = [
            col for col in state_df.columns
            if "average" in col.lower()
            and "price" in col.lower()
        ]

        if price_columns and "state" in state_df.columns:

            price_column = price_columns[0]

            chart_df = (
                state_df[
                    ["state", price_column]
                ]
                .sort_values(
                    price_column,
                    ascending=False
                )
                .head(10)
                .set_index("state")
            )

            st.subheader("Top 10 States by Average Price")

            st.bar_chart(chart_df)

    st.divider()

    # MARKET COMPARISON

    st.subheader("🏪 Market Price Comparison")

    market_data = fetch_data("/markets")

    if market_data is not None and len(market_data) > 0:

        market_df = pd.DataFrame(market_data)

        st.dataframe(
            market_df,
            use_container_width=True,
            hide_index=True
        )

        if "average_modal_price" in market_df.columns:

            st.subheader(
                "Top 10 Markets by Average Modal Price"
            )

            top_markets = (
                market_df.sort_values(
                    "average_modal_price",
                    ascending=False
                )
                .head(10)
                .copy()
            )

            top_markets["Market"] = (
                top_markets["market"]
                + " - "
                + top_markets["state"]
            )

            top_markets = top_markets.set_index("Market")

            st.bar_chart(
                top_markets["average_modal_price"]
            )

    st.divider()

    st.info(
        "Note: Overall market averages can combine different "
        "commodities. Commodity-specific comparisons provide "
        "more meaningful price insights."
    )


# =========================================
# 9. ABOUT PROJECT PAGE
# =========================================

elif selected_page == "ℹ️ About Project":

    st.header("ℹ️ About AgriPulse India")

    st.subheader(
        "Smart Agricultural Market Intelligence Platform"
    )

    st.markdown("""
    <div class="about-card">
        <h3>🌾 Project Overview</h3>
        <p>
            AgriPulse India is an end-to-end data analytics project
            designed to analyze agricultural commodity prices across
            Indian agricultural markets (mandis).
        </p>
        <p>
            The platform brings together data processing, SQL-based
            business analytics, an API backend, and interactive
            dashboards to make agricultural market information easier
            to explore.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # PROJECT OBJECTIVES

    st.markdown("""
    <div class="about-card">
        <h3>🎯 Project Objectives</h3>
        <ul>
            <li>Analyze agricultural commodity prices across Indian markets.</li>
            <li>Compare commodity prices between states and markets.</li>
            <li>Identify expensive and affordable markets.</li>
            <li>Explore market-level price differences.</li>
            <li>Generate actionable insights from agricultural market data.</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

    # DATA SOURCE

    st.markdown("""
    <div class="about-card">
        <h3>📂 Data Source</h3>
        <p><b>AGMARKNET – Agricultural Marketing Information System</b></p>
        <p>
            The project uses agricultural market price information,
            including state, district, market, commodity, variety,
            grade and minimum, maximum and modal prices.
        </p>
        <p>
            The current dataset contains one day's market observations
            (09 December 2026). It supports market comparisons, but it
            should not be interpreted as a historical price trend.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # TECHNOLOGY STACK

    st.subheader("🛠️ Technology Stack")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="about-card">
            <h3>📊 Data Analytics</h3>
            <ul>
                <li>Python</li>
                <li>Pandas</li>
                <li>NumPy</li>
                <li>Matplotlib</li>
                <li>Seaborn</li>
                <li>Statistics</li>
            </ul>
            <h3>🗄️ Database</h3>
            <ul>
                <li>MySQL</li>
                <li>SQL Analytical Views</li>
                <li>CTEs</li>
                <li>Window Functions</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="about-card">
            <h3>⚡ Backend</h3>
            <ul>
                <li>FastAPI</li>
                <li>REST API</li>
                <li>SQLAlchemy</li>
            </ul>
            <h3>🌐 Frontend</h3>
            <ul>
                <li>Streamlit</li>
                <li>Pandas</li>
                <li>Interactive Charts</li>
            </ul>
            <h3>📈 Visualization</h3>
            <ul>
                <li>Power BI</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # PROJECT ARCHITECTURE - FULL WIDTH

    st.markdown("""
    <div class="architecture-card">
        <h3>🏗️ Project Architecture</h3>
        <pre>
AGMARKNET DATA SOURCE
          |
          v
PYTHON DATA PROCESSING
          |
          v
DATA CLEANING & EDA
          |
          v
MYSQL DATABASE
          |
          v
SQL BUSINESS ANALYTICS
          |
          v
FASTAPI BACKEND
          |
          v
STREAMLIT APPLICATION
          |
          v
POWER BI DASHBOARD
        </pre>
    </div>
    """, unsafe_allow_html=True)

    # PROJECT DATASET

    st.subheader("📊 Project Dataset")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Records",
        "17,563"
    )

    col2.metric(
        "Total Commodities",
        "266"
    )

    col3.metric(
        "Total States",
        "29"
    )

    # PROJECT VISION

    st.markdown("""
    <div class="vision-card">
        <h3>🌾 Project Vision</h3>
        <p>
            Turning Agricultural Market Data into Actionable Intelligence.
        </p>
        <p>
            The project can be extended with historical price data,
            automated data ingestion, weather information, and
            commodity price forecasting as future enhancements.
        </p>
    </div>
    """, unsafe_allow_html=True)


# =========================================
# 10. COMMON FOOTER
# =========================================

st.markdown("""
<div class="app-footer">
    <b>🌾 AgriPulse India</b><br>
    Agricultural Market Intelligence Platform<br>
    Built using Python | MySQL | FastAPI | Streamlit | Power BI<br>
    End-to-End Data Analytics Capstone Project
</div>
""", unsafe_allow_html=True)