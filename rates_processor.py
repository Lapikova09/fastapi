from utils import TIME_PERIODS, CURRENCY_IDS


class RatesProcessor:
    def __init__(self, converter):
        self.converter = converter

    def sort_currencies(self, currencies, sort_by="value_desc"):
        rates = currencies.get("rates", {})

        rates_list = list(rates.items())

        if sort_by == "value_desc":
            sorted_rates_list = sorted(rates_list, key=lambda item: item[1], reverse=True)
        elif sort_by == "value_asc":
            sorted_rates_list = sorted(rates_list, key=lambda item: item[1])
        elif sort_by == "alpha":
            sorted_rates_list = sorted(rates_list, key=lambda item: item[0])
        else:
            print("Некорректный параметр sort_by. Используется сортировка по умолчанию 'value_desc'.")
            sorted_rates_list = sorted(rates_list, key=lambda item: item[1], reverse=True)

        sorted_rates_dict = dict(sorted_rates_list)
        return sorted_rates_dict

    def filter_currencies(self, currencies, allowed):
        rates = currencies.get("rates", {})

        filtered = {cur: rate for cur, rate in rates.items() if cur in allowed}
        return filtered

    def get_biggest_change(self, time_period):
        days = TIME_PERIODS[time_period]
        changes = {}

        for currency in CURRENCY_IDS:
            stats = self.converter.get_statistics(days, currency)

            values = [item["Cur_OfficialRate"] for item in stats]
            max_rate = max(values)
            min_rate = min(values)
            change = max_rate - min_rate

            changes[currency] = {
                "max_rate": max_rate,
                "min_rate": min_rate,
                "change": round(change, 4)
            }

        return changes

    def convert(self, amount, to_currency):
        rates = self.converter.get_rates()["rates"]
        result = amount * rates[f"{to_currency}"]
        return result
