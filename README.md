# 🌾 AgriPulse India
### Smart Agricultural Market Intelligence & Price Analytics Platform

**Turning Agricultural Market Data into Actionable Intelligence.**

AgriPulse India is an end-to-end Data Analytics project designed to analyze agricultural commodity prices across Indian agricultural markets (mandis).

The platform integrates Python, MySQL, SQL, FastAPI, Streamlit and Power BI to transform agricultural market data into meaningful business insights.

---

## 🎯 Project Objectives

- Analyze agricultural commodity prices across Indian markets.
- Compare commodity prices between states and markets.
- Identify expensive and affordable markets.
- Explore market-level price differences.
- Perform statistical analysis and identify potential price anomalies.
- Build interactive dashboards for data-driven decision-making.

---

## 📊 Dataset Information

**Data Source:** AGMARKNET – Agricultural Marketing Information System

The dataset contains agricultural market price information.

| Attribute | Value |
|---|---:|
| Total Records | 17,563 |
| Total Commodities | 266 |
| Total States | 29 |
| Total Districts | 522 |
| Total Markets | 1,813 |
| Dataset Date | 09 December 2026 |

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

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Data Analysis | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Statistics | SciPy, Statsmodels |
| Database | MySQL |
| Query Language | SQL |
| Backend | FastAPI |
| API Testing | Swagger UI |
| Frontend | Streamlit |
| Business Intelligence | Power BI |
| Database Connectivity | SQLAlchemy, PyMySQL |

---

## 🏗️ Project Architecture

```text
AGMARKNET DATA
      |
      v
PYTHON DATA INGESTION
      |
      v
DATA CLEANING & EDA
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
      v
FASTAPI BACKEND
      |
      v
STREAMLIT APPLICATION
      |
      v
POWER BI DASHBOARD
```

---

## 🔍 Data Analytics Workflow

### 1. Data Inspection
- Examined dataset structure.
- Checked records and column information.
- Analyzed unique states, commodities and markets.

### 2. Data Cleaning
- Standardized column names.
- Removed unnecessary whitespace.
- Converted date columns.
- Converted price columns into numeric formats.
- Checked missing values and duplicate records.
- Validated price relationships.

### 3. Exploratory Data Analysis
- Commodity-wise market coverage.
- State-wise market coverage.
- Commodity price summaries.
- Price distribution analysis.

### 4. Statistical Analysis
- Descriptive statistics.
- Standard deviation.
- Coefficient of variation.
- Pearson correlation.
- Spearman correlation.
- Potential price anomaly investigation.
- IQR-based outlier detection.

---

## 🗄️ MySQL Database & SQL Analytics

Created the `agripulse_db` database and imported 17,563 cleaned records.

### SQL Concepts Implemented

- SELECT, WHERE, GROUP BY and ORDER BY.
- Aggregate functions.
- Joins.
- Common Table Expressions (CTEs).
- Window functions.
- RANK() and DENSE_RANK().
- ROW_NUMBER().
- Running averages.
- IQR-based outlier detection.
- Analytical SQL views.

### Analytical Views

1. `vw_overall_market_kpis`
2. `vw_commodity_market_analysis`
3. `vw_state_market_analysis`
4. `vw_market_price_comparison`
5. `vw_commodity_top_market_ranking`
6. `vw_market_comparison_detail`

---

## 📈 Power BI Dashboard

Developed a three-page interactive Power BI dashboard to analyze agricultural market prices across India.

### Page 1 – Executive Overview

- Total records.
- Total commodities.
- Total states.
- Total markets.
- Average modal price.
- Top 10 commodities.
- State-wise market coverage.

![Executive Overview](screenshots/executive_overview.png)

### Page 2 – Commodity Intelligence

- Commodity selection.
- Average, minimum and maximum modal prices.
- Commodity market summary.
- Top market comparisons.
- Commodity price range analysis.

![Commodity Intelligence](screenshots/commodity_intelligence.png)

### Page 3 – Market Comparison

- State filter.
- Commodity filter.
- Cheapest markets.
- Most expensive markets.
- Market-wise price comparison.

![Market Comparison](screenshots/market_comparison.png)

---
## ⚡ FastAPI Backend

Developed REST API endpoints to retrieve agricultural market information from MySQL.

### Main API Endpoints

| Endpoint | Description |
|---|---|
| `/` | API welcome message |
| `/health` | Database connection health |
| `/commodities` | Commodity summaries |
| `/markets` | Market information |
| `/prices` | Agricultural price records |
| `/analytics/commodity-statistics` | Commodity statistics |
| `/analytics/top-10-expensive-commodities` | Expensive commodities |
| `/analytics/state-price-comparison` | State-wise price comparison |
| `/analytics/top-10-markets` | Top market analysis |

### API Documentation

FastAPI Swagger documentation is available at:

```text
http://127.0.0.1:8000/docs
```

---

## 🌐 Streamlit Application

Developed an interactive frontend connected to the FastAPI backend.

### Application Pages

**1. Dashboard**
- API connection status.
- Market overview.
- Commodity summary.
- Expensive commodity analysis.
- State-wise comparison.

**2. Commodity Explorer**
- Commodity dropdown.
- State dropdown.
- Average modal price.
- Minimum and maximum prices.
- Market-wise price chart.

**3. Market Analysis**
- State-wise price comparison.
- Top 10 states.
- Market price comparison.
- Top 10 markets.

**4. About Project**
- Project objectives.
- Data source.
- Technology stack.
- Project architecture.
- Dataset information.

---

## 💡 Key Analytical Findings

- The dataset contains 17,563 agricultural market price records.
- Tamil Nadu contributes approximately 40.3% of the records.
- Tomato, Onion and Brinjal are among the most frequently recorded commodities.
- Price distributions vary significantly across commodities.
- Potato showed a higher coefficient of variation than Tomato and Onion among the three selected commodities.
- Statistical outliers were identified for Tomato, Onion and Potato using the IQR method.

**Note:** The dataset represents one reporting date. Price differences across markets should not be interpreted as historical price trends or temporal volatility. Commodity units and market coverage should also be considered when comparing prices.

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
│   ├── processed/
│   └── external/
│
├── notebooks/
│
├── powerbi/
│   └── AgriPulse_India_Dashboard.pbix
│
├── reports/
│   ├── eda/
│   └── statistics/
│
├── sql/
│
├── src/
│   └── database/
│
├── streamlit_app/
│   └── app.py
│
├── tests/
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

## 🚀 How to Run the Project

### Step 1 – Clone Repository

```bash
git clone https://github.com/samarthamle/AgriPulse-India-Market-Intelligence.git
```

### Step 2 – Navigate to Project

```bash
cd AgriPulse-India-Market-Intelligence
```

### Step 3 – Create Virtual Environment

```bash
python -m venv venv
```

### Step 4 – Activate Environment (Windows)

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6 – Configure Environment Variables

Create a `.env` file in the project root.

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=agripulse_db
```

Replace the example password with your local MySQL password.

### Step 7 – Start FastAPI

```bash
python -m uvicorn api.main:app --reload
```

### Step 8 – Start Streamlit

Open another terminal and run:

```bash
streamlit run streamlit_app/app.py
```

### Step 9 – Open Application

```text
http://localhost:8501
```

---

## 🔐 Security

- Database credentials are stored in environment variables.
- `.env` is excluded using `.gitignore`.
- The virtual environment is excluded from version control.

---

## 🌱 Future Enhancements

- Historical agricultural price analysis.
- Weather and agricultural price relationship analysis.
- Price forecasting using time-series models.
- Automated data ingestion.
- Data quality monitoring.
- Scheduled dashboard refresh.

---

## 👨‍💻 Author

**Samarth Amale**

B.Tech – Data Science

**Areas of Interest:**
- Data Analytics
- SQL & Database Management
- Python
- Business Intelligence
- Data Engineering

---

### 🌾 AgriPulse India

**Turning Agricultural Market Data into Actionable Intelligence.**
```

