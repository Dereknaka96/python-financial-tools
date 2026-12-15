import requests
url = "https://api.frankfurter.dev/v1/currencies"

def get_json(url):
    try:
        response = requests.get(url)
    except requests.exceptions.ConnectionError as error:
        print(f"Request failed: {error}")
        return None
    if response.status_code != 200:
        return None
    return response.json()


def list_currencies():
    currencies = get_json(url)
    if currencies is None:
        print("Invalid data request")
    else:    
        for code, currency in currencies.items():
            print(f"{code} - {currency}")


def convert_amount():
    base = input("Base currency (Abb): ").strip().upper()
    target = input("Target currency (Abb): ").strip().upper()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("The amount must be a number")
        return

    url = f"https://api.frankfurter.dev/v1/latest?base={base}&symbols={target}"
    data = get_json(url)

    if data is None:
        print("Could not get the rate. Check the currency codes and try again.")
    else:
        result = amount * data["rates"][target]
        print(f"FX date: {data["date"]}")
        print(f"FX: {data["rates"][target]}")
        print(f"Amount: {result:,.2f}")

convert_amount()