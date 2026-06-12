import requests

def fetch_rates() -> list[dict]:
    response = requests.get("https://www.cbr-xml-daily.ru/daily_json.js")
    response.raise_for_status()

    data = response.json()

    valutes = data['Valute']
    result: list[dict] = []

    for v in valutes:
        result.append(valutes[v])

    return result
