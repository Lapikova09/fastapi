import requests
from datetime import timedelta, datetime
from enum import Enum
from utils import CURRENCY_IDS


class CurrencyType(Enum):
    USD = "USD"
    BYN = "BYN"
    RUB = "RUB"
    EUR = "EUR"
    PLN = "PLN"


NBRB_API_URLS = {
    CurrencyType.USD: "https://api.nbrb.by/exrates/rates/431",
    CurrencyType.RUB: "https://api.nbrb.by/exrates/rates/456",
    CurrencyType.EUR: "https://api.nbrb.by/exrates/rates/451",
    CurrencyType.PLN: "https://api.nbrb.by/exrates/rates/452",
}


class CurrencyConverter:
    def __init__(self):
        self._currency_data = {}
        self.update_data()

    def update_data(self):
        usd_response = requests.get(NBRB_API_URLS[CurrencyType.USD]).json()
        rub_response = requests.get(NBRB_API_URLS[CurrencyType.RUB]).json()
        eur_response = requests.get(NBRB_API_URLS[CurrencyType.EUR]).json()
        pln_response = requests.get(NBRB_API_URLS[CurrencyType.PLN]).json()

        usd_in_byn = float(usd_response["Cur_OfficialRate"] / usd_response["Cur_Scale"])
        rub_in_byn = float(rub_response["Cur_OfficialRate"] / rub_response["Cur_Scale"])
        eur_in_byn = float(eur_response["Cur_OfficialRate"] / eur_response["Cur_Scale"])
        pln_in_byn = float(pln_response["Cur_OfficialRate"] / pln_response["Cur_Scale"])

        self._currency_data[CurrencyType.BYN] = 1.0
        self._currency_data[CurrencyType.USD] = usd_in_byn
        self._currency_data[CurrencyType.RUB] = rub_in_byn
        self._currency_data[CurrencyType.EUR] = eur_in_byn
        self._currency_data[CurrencyType.PLN] = pln_in_byn

        print(f"Currency data updated: {self._currency_data}")

        return True

    def get_rates(self):
        current_date = datetime.now().strftime("%Y-%m-%d")
        currency_dict = {currency.name: value for currency, value in self._currency_data.items()}
        return {
            "base": CurrencyType.BYN.value,
            "date": current_date,
            "rates": currency_dict
        }

    def get_statistics(self, days, currency=""):
        cur_id = CURRENCY_IDS[f"{currency}"]
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        start_date_str = start_date.strftime("%Y-%m-%d")
        end_date_str = end_date.strftime("%Y-%m-%d")

        url = f"https://api.nbrb.by/exrates/rates/dynamics/{cur_id}"
        params = {
            "startdate": start_date_str,
            "enddate": end_date_str
        }
        response = requests.get(url, params=params)
        return response.json()
