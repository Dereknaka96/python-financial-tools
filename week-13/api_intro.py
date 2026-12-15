import requests

url = "https://api.frankfurter.dev/v1/latest?symbols=USD,GBP"

def get_rates(url):
    try:
        response = requests.get(url)
    except requests.exceptions.ConnectionError as error:
        print(f"Request failed: {error}")
        return None
    if response.status_code != 200:
        return None
    return response.json()

amount_1 = 1
amount_2 = 100

def currency_converter(amount, rate):
    result = amount * rate
    return result

data = get_rates(url)
if data is None: 
    print("Could not get exchange rates (serving error).")
else:
    usd_rate = data["rates"]["USD"]
    gbp_rate = data["rates"]["GBP"]
    date = data["date"]

    print(f"{amount_1} EUR = {currency_converter(amount_1, usd_rate):,.2f} USD (rates from {date})")
    print(f"{amount_2} EUR = {currency_converter(amount_2, usd_rate):,.2f} USD")
    print(f"{amount_2} EUR = {currency_converter(amount_2, gbp_rate):,.2f} GBP")







