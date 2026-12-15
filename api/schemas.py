from pydantic import BaseModel
from typing import Optional


class CommodityResponse(BaseModel):
    commodity: str
    total_records: int
    total_states: int
    total_markets: int
    average_modal_price: float
    minimum_modal_price: float
    maximum_modal_price: float


class MarketPriceResponse(BaseModel):
    state: str
    district: str
    market: str
    commodity: str
    total_records: int
    average_modal_price: float
    minimum_modal_price: float
    maximum_modal_price: float


