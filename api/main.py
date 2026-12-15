from fastapi import FastAPI, HTTPException
from sqlalchemy import text
from typing import List

from api.database import engine
from api.schemas import CommodityResponse, MarketPriceResponse

# Create FastAPI application
app = FastAPI(
    title="AgriPulse India API",
    description="Agricultural Market Intelligence & Price Analytics API",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to AgriPulse India API",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    try:
        with engine.connect() as connection:
            connection.execute(text("SELECT 1"))

        return {
            "status": "Healthy",
            "database": "Connected"
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"Database connection failed: {str(error)}"
        )


@app.get("/commodities", response_model=List[CommodityResponse])
def get_commodities():
    try:
        query = text("""
            SELECT
                commodity,
                total_records,
                total_states,
                total_markets,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_commodity_market_analysis
            ORDER BY total_records DESC
        """)

        with engine.connect() as connection:
            result = connection.execute(query)
            return [dict(row) for row in result.mappings().all()]

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/markets", response_model=List[MarketPriceResponse])
def get_markets():
    try:
        query = text("""
            SELECT
                state,
                district,
                market,
                commodity,
                total_records,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_market_comparison_detail
            ORDER BY average_modal_price DESC
        """)

        with engine.connect() as connection:
            result = connection.execute(query)
            return [dict(row) for row in result.mappings().all()]

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))


@app.get("/prices")
def get_prices(
    commodity: str = None,
    state: str = None,
    arrival_date: str = None
):
    try:
        query = """
            SELECT
                arrival_date,
                commodity,
                state,
                market,
                modal_price
            FROM agmarknet_prices
            WHERE 1=1
        """

        params = {}

        if commodity:
            query += " AND commodity = :commodity"
            params["commodity"] = commodity

        if state:
            query += " AND state = :state"
            params["state"] = state

        if arrival_date:
            query += " AND arrival_date = :arrival_date"
            params["arrival_date"] = arrival_date

        query += " ORDER BY arrival_date DESC, commodity"

        with engine.connect() as connection:
            result = connection.execute(text(query), params)

            return [
                dict(row)
                for row in result.mappings().all()
            ]

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))

@app.get("/analytics/commodity-statistics")
def commodity_statistics():
    try:
        query = text("""
            SELECT
                commodity,
                total_records,
                total_states,
                total_markets,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_commodity_market_analysis
            ORDER BY average_modal_price DESC
        """)

        with engine.connect() as connection:
            result = connection.execute(query)

            return [
                dict(row)
                for row in result.mappings().all()
            ]

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.get("/analytics/top-10-expensive-commodities")
def top_expensive_commodities():
    try:
        query = text("""
            SELECT
                commodity,
                total_records,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_commodity_market_analysis
            ORDER BY average_modal_price DESC
            LIMIT 10
        """)

        with engine.connect() as connection:
            result = connection.execute(query)

            return [
                dict(row)
                for row in result.mappings().all()
            ]

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )


@app.get("/analytics/state-price-comparison")
def state_price_comparison():
    try:
        query = text("""
            SELECT
                state,
                total_records,
                total_districts,
                total_markets,
                total_commodities,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_state_market_analysis
            ORDER BY average_modal_price DESC
        """)

        with engine.connect() as connection:
            result = connection.execute(query)

            return [
                dict(row)
                for row in result.mappings().all()
            ]

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )

@app.get("/analytics/top-10-markets")
def top_10_markets():
    try:
        query = text("""
            SELECT
                state,
                district,
                market,
                commodity,
                total_records,
                average_modal_price,
                minimum_modal_price,
                maximum_modal_price
            FROM vw_market_comparison_detail
            ORDER BY average_modal_price DESC
            LIMIT 10
        """)

        with engine.connect() as connection:
            result = connection.execute(query)

            return [
                dict(row)
                for row in result.mappings().all()
            ]

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        )