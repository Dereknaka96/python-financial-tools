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

list_currencies()