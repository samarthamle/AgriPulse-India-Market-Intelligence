# 🌾 AgriPulse India
### Smart Agricultural Market Intelligence & Price Analytics Platform

**Turning Agricultural Market Data into Actionable Intelligence.**

AgriPulse India is an end-to-end Data Analytics project designed to analyze agricultural commodity prices across Indian agricultural markets (mandis). It combines Python-based data processing, statistical analysis, MySQL database management, advanced SQL analytics, Power BI dashboards, a FastAPI backend, and an interactive Streamlit application.

The platform helps explore commodity prices, compare agricultural markets, identify price differences, and generate meaningful insights from market data.

---

## 🌐 Live Project Links

| Component | Link |
|---|---|
| Streamlit Application | https://agripulse-india-market-intelligence-gbzfjfpngwhesvx7jfnfkr.streamlit.app/ |
| FastAPI Backend | https://web-production-b4f6b67b.up.railway.app |
| API Documentation (Swagger) | https://web-production-b4f6b67b.up.railway.app/docs |
| GitHub Repository | https://github.com/samarthamle/AgriPulse-India-Market-Intelligence |

---

## 🎯 Project Objectives

- Analyze agricultural commodity prices across Indian markets.
- Compare commodity prices across states, districts, and mandis.
- Identify markets with relatively higher and lower commodity prices.
- Analyze market-level price differences and price dispersion.
- Perform data cleaning, exploratory data analysis, and statistical analysis.
- Develop SQL-based business analytics using views, CTEs, and window functions.
- Build interactive dashboards for market intelligence.
- Provide analytical insights through a REST API and web application.

---

## 📊 Dataset Information

**Data Source:** AGMARKNET – Agricultural Marketing Information System

The project uses agricultural market price data containing information about states, districts, markets, commodities, varieties, grades, and minimum, maximum, and modal prices.

### Dataset Overview

| Metric | Value |
|---|---:|
| Total Records | 17,563 |
| Total Columns | 10 |
| States | 29 |
| Districts | 522 |
| Markets | 1,813 |
| Commodities | 266 |
| Data Date | 09 December 2026 |
| Missing Values | 0 |
| Duplicate Records | 0 |

### Dataset Columns

- State
- District
- Market
- Commodity
- Variety
- Grade
- Arrival Date
- Minimum Price
- Maximum Price
- Modal Price

### Data Quality and Limitations

- Checked missing values and duplicate records.
- Standardized column names and text fields.
- Converted date and price columns into appropriate data types.
- Investigated unusually low prices and flagged potential anomalies.
- Retained flagged observations for further investigation instead of automatically deleting them.

**Important dataset limitation:** The current dataset represents one day's market observations. It supports market and commodity comparisons but cannot establish historical price trends or seasonal patterns. State representation is also uneven, with Tamil Nadu contributing approximately 40.3% of the records. Prices across different commodities should not be compared directly without considering their respective units.

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Manipulation | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn |
| Statistical Analysis | Descriptive Statistics, Correlation, IQR |
| Database | MySQL |
| Query Language | SQL |
| Advanced SQL | CTEs, Window Functions, Analytical Views |
| Business Intelligence | Microsoft Power BI |
| Backend | FastAPI, SQLAlchemy |
| Frontend | Streamlit |
| API | REST API |
| Deployment | Railway, Streamlit Community Cloud |
| Version Control | Git, GitHub |

---

## 🏗️ Project Architecture

```text
                 AGMARKNET DATA SOURCE
                           |
                           v
                  PYTHON DATA INGESTION
                           |
                           v
               DATA CLEANING & PREPROCESSING
                           |
                           v
             EXPLORATORY DATA ANALYSIS (EDA)
                           |
                           v
                 STATISTICAL ANALYSIS
                           |
                           v
                    MYSQL DATABASE
                           |
                           v
               SQL BUSINESS ANALYTICS
                           |
                  -----------------
                  |               |
                  v               v
             POWER BI         FASTAPI BACKEND
             DASHBOARD             |
                                   v
                          STREAMLIT APPLICATION
                                   |
                                   v
                         INTERACTIVE INSIGHTS
```

---

## 🔄 Data Analytics Workflow

### 1. Data Inspection
- Examined the raw AGMARKNET dataset.
- Reviewed dataset dimensions, columns, and data types.
- Checked the overall data distribution.

### 2. Data Quality Assessment
- Checked missing values.
- Identified duplicate records.
- Validated date and price fields.
- Investigated unusual price observations.

### 3. Data Cleaning
- Standardized column names.
- Cleaned text fields.
- Converted date columns.
- Converted price columns into numeric data types.
- Exported the cleaned dataset.

### 4. Exploratory Data Analysis
- Analyzed commodity distribution.
- Examined state and market representation.
- Compared agricultural commodity prices.
- Created visualizations to understand data patterns.

### 5. Anomaly Investigation
- Investigated unusually low commodity prices.
- Applied statistical techniques to identify potential anomalies.
- Flagged unusual records for further investigation.
- Retained original observations for analytical transparency.

### 6. Statistical Analysis
- Calculated descriptive statistics.
- Analyzed commodity-level price distributions.
- Compared state-level price patterns.
- Examined price variation using the coefficient of variation.
- Performed correlation analysis.

### 7. Database and Business Analytics
- Imported cleaned records into MySQL.
- Created analytical SQL views.
- Used CTEs and window functions.
- Developed market and commodity comparison queries.

### 8. Dashboard and Application Development
- Built a three-page Power BI dashboard.
- Developed REST API endpoints using FastAPI.
- Created an interactive Streamlit application.
- Connected the deployed API to the Railway MySQL database.

---

## 🗄️ MySQL Database & SQL Analytics

**Database:** `agripulse_db` (local) / `railway` (deployed)

**Main Table:** `agmarknet_prices`

The database stores cleaned agricultural market price records and supports analytical queries for commodity, state, and market comparisons.

### Analytical SQL Views

| View Name | Purpose |
|---|---|
| `vw_overall_market_kpis` | Overall market performance indicators |
| `vw_commodity_market_analysis` | Commodity-level market analysis |
| `vw_state_market_analysis` | State-level price analysis |
| `vw_market_price_comparison` | Market price comparisons |
| `vw_commodity_top_market_ranking` | Commodity-wise market rankings |
| `vw_market_comparison_detail` | Detailed market and commodity comparisons |

### SQL Concepts Applied

- SELECT, WHERE, GROUP BY, ORDER BY
- Aggregate Functions
- JOIN Operations
- Common Table Expressions (CTEs)
- Window Functions
- RANK() and DENSE_RANK()
- ROW_NUMBER()
- CASE Statements
- Subqueries
- Statistical calculations
- Market ranking and price comparison

---

## 📈 Power BI Dashboard

The Power BI dashboard provides an interactive view of agricultural market performance.

It contains three analytical pages.

### 1. Executive Overview

Provides a high-level summary of agricultural market data, including key performance indicators and overall market insights.

![Executive Overview](screenshots/executive_overview.png)

### 2. Commodity Intelligence

Explores commodity-level information and supports analysis of commodity prices across agricultural markets.

![Commodity Intelligence](screenshots/commodity_intelligence.png)

### 3. Market Comparison

Enables state and commodity-based market comparisons to explore differences in modal prices.

![Market Comparison](screenshots/market_comparison.png)

**Dashboard File:** `powerbi/AgriPulse_India_Dashboard.pbix`

---

## ⚡ FastAPI Backend

The FastAPI backend provides REST API endpoints to retrieve agricultural market information and analytical results from the MySQL database.

### Deployed Backend

https://web-production-b4f6b67b.up.railway.app

### API Documentation

https://web-production-b4f6b67b.up.railway.app/docs

### Available API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API welcome endpoint |
| `/health` | API health check |
| `/commodities` | Retrieve commodity information |
| `/markets` | Retrieve market information |
| `/prices` | Retrieve agricultural price records |
| `/analytics/commodity-statistics` | Commodity-level statistics |
| `/analytics/top-10-expensive-commodities` | Top 10 expensive commodities |
| `/analytics/state-price-comparison` | State-level price comparison |
| `/analytics/top-10-markets` | Top 10 markets by average modal price |

The deployed API is connected to the Railway MySQL database. The available GET endpoints have been tested successfully.

---

## 🌐 Streamlit Application

AgriPulse India includes an interactive Streamlit application connected to the deployed FastAPI backend.

### Application Pages

| Page | Description |
|---|---|
| Dashboard | Displays market overview and key analytical information |
| Commodity Explorer | Explores commodity prices with interactive filters |
| Market Analysis | Compares agricultural markets and state-level prices |
| About Project | Explains project objectives, architecture, and technology stack |

### Application Features

- Interactive dashboard interface.
- Commodity and state filters.
- Market price comparisons.
- API connectivity.
- Dynamic data retrieval.
- Interactive charts and tables.
- Responsive application layout.

**Deployment:** Streamlit Community Cloud

---

## 🔍 Key Analytical Findings

- The dataset contains 17,563 agricultural market price observations across 29 states.
- The dataset covers 266 commodities and 1,813 agricultural markets.
- No missing values or duplicate records were identified during the initial data quality assessment.
- Price distributions vary across commodities and markets.
- Potential price anomalies were identified for further investigation without automatically removing records.
- Commodity-specific comparisons provide more meaningful insights than comparing overall prices across different commodities.
- The coefficient of variation helps examine relative price dispersion within comparable groups.

**Analytical consideration:** The dataset covers a single date. Therefore, the analysis focuses on market comparisons and price distribution rather than historical price forecasting or time-series trends.

---

## 📁 Project Structure

```text
AgriPulse-India-Market-Intelligence/
│
├── api/
│   ├── main.py
│   ├── database.py
│   └── schemas.py
│
├── data/
│   ├── raw/
│   │   └── agmarknet_mandi_prices.csv
│   │
│   └── processed/
│       ├── agmarknet_cleaned.csv
│       └── agmarknet_anomaly_flagged.csv
│
├── notebooks/
│   ├── 01_data_inspection.py
│   ├── 02_data_quality_checks.py
│   ├── 03_data_cleaning.py
│   ├── 04_exploratory_data_analysis.py
│   ├── 05_price_anomaly_investigation.py
│   ├── 06_anomaly_flagging.py
│   ├── 07_statistical_analysis.py
│   └── 08_correlation_analysis.py
│
├── powerbi/
│   └── AgriPulse_India_Dashboard.pbix
│
├── reports/
│   ├── eda/
│   └── statistics/
│
├── screenshots/
│   ├── executive_overview.png
│   ├── commodity_intelligence.png
│   └── market_comparison.png
│
├── sql/
│   ├── 01_create_agripulse_database.sql
│   ├── 02_create_agmarknet_table.sql
│   ├── 03_business_analytics.sql
│   └── 04_railway_business_analytics_views.sql
│
├── src/
│   └── database/
│       ├── import_agmarknet_data.py
│       ├── import_to_railway.py
│       └── mysql_connection.py
│
├── streamlit_app/
│   └── app.py
│
├── .gitignore
├── Procfile
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project Locally

### Prerequisites

Install the following:

- Python
- MySQL Server
- MySQL Workbench
- Git
- Power BI Desktop

### 1. Clone the Repository

```bash
git clone https://github.com/samarthamle/AgriPulse-India-Market-Intelligence.git
```

### 2. Navigate to the Project Folder

```bash
cd AgriPulse-India-Market-Intelligence
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Database

- Start your MySQL Server.
- Create the database using the SQL scripts in the `sql/` directory.
- Configure the database connection environment variables required by the application.
- Keep database credentials in your local `.env` file.
- Never upload database passwords or other secrets to GitHub.

### 7. Start the FastAPI Backend

Open the first terminal:

```bash
python -m uvicorn api.main:app --reload
```

Local API:

```text
http://127.0.0.1:8000
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 8. Start the Streamlit Application

Open a second terminal:

```bash
streamlit run streamlit_app/app.py
```

The application will open in your browser.

### 9. Open the Power BI Dashboard

Open:

```text
powerbi/AgriPulse_India_Dashboard.pbix
```

Configure the appropriate MySQL connection if required.

---

## 🔐 Security

- Database credentials are stored in environment variables.
- `.env` is excluded from Git tracking through `.gitignore`.
- Sensitive credentials are not committed to the GitHub repository.
- The deployed backend uses environment variables for database connectivity.

---

## 🚀 Future Enhancements

- Integrate historical agricultural price datasets.
- Automate daily AGMARKNET data ingestion.
- Integrate weather information through the Open-Meteo API.
- Explore relationships between weather conditions and commodity prices.
- Develop commodity price forecasting models.
- Implement automated data quality monitoring.
- Add more analytical dashboards and market intelligence features.
- Introduce automated testing and monitoring.

---

## 👨‍💻 Author

**Samarth Amale**

B.Tech – Data Science

Interested in Data Analytics, Business Intelligence, SQL, Python, and Data Engineering.

- GitHub: https://github.com/samarthamle
- LinkedIn: https://www.linkedin.com/in/samarth-amale-744a7325a/

---

## ⭐ Project Vision

AgriPulse India aims to transform agricultural market data into meaningful insights that make commodity price information easier to explore, compare, and understand.

**Turning Agricultural Market Data into Actionable Intelligence.**