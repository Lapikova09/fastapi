import uvicorn
from fastapi import FastAPI
from typing import Optional
from exchange_api_client import CurrencyConverter
from rates_processor import RatesProcessor
from fastapi import Query

app = FastAPI(title="Currency Analytics Microservice")

converter = CurrencyConverter()
processor = RatesProcessor(converter)


@app.get("/allInfo", tags=["currency"])
def get_rates():
    return converter.get_rates()


@app.get("/rates/sort", tags=["currency"])
def get_sorted_rates(sort_type: Optional[str] = Query(
    default="value_desc",
    description="Тип сортировки(value_desc, value_asc, alpha)")
):
    return processor.sort_currencies(converter.get_rates(), sort_type)


@app.get("/rates/filter", tags=["currency"])
def get_filtered_rates(allowed: str = Query(..., description="Желаемые валюты")):
    return processor.filter_currencies(converter.get_rates(), allowed)


@app.get("/rates/stats", tags=["currency"])
def get_stats(days: int = Query(..., description="Количество дней(не считая сегодня)"),
              currency: str = Query(..., description="Валюта")):
    return converter.get_statistics(days, currency)


@app.get("/rates/biggestChange", tags=["currency"])
def get_biggest_change(period: str = Query(..., description="Период(Неделя, Месяц, Год)")):
    return processor.get_biggest_change(period)


@app.get("/rates/convert", tags=["currency"])
def get_biggest_change(
        amount: float = Query(..., description="Сумма"),
        currency: str = Query(..., description="Валюта")
):
    return processor.convert(amount, currency)


if __name__ == "__main__":

    print("Starting API server. Visit http://127.0.0.1:8000/docs")
    uvicorn.run(app, host="127.0.0.1", port=8000)
