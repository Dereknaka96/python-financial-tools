import requests

BASE_URL = "https://api.frankfurter.dev/v1"                   
CURRENCIES_URL = f"{BASE_URL}/currencies"


def get_json(url):                                               
    try:
        response = requests.get(url, timeout=10)
    except requests.exceptions.ConnectionError as error:
        print(f"Request failed: {error}")
        return None
    if response.status_code != 200:
        return None
    return response.json()


def currency_converter(amount, rate):                           
    return amount * rate


def list_currencies():                                          
    currencies = get_json(CURRENCIES_URL)
    if currencies is None:
        print("Could not get the list of currencies. Please try again later.")
        return
    for code, name in currencies.items():
        print(f"{code} - {name}")


def convert_amount():                                             
    base = input("From currency (e.g. EUR): ").strip().upper()
    target = input("To currency (e.g. USD): ").strip().upper()
    try:
        amount = float(input("Amount: "))
    except ValueError:
        print("The amount must be a number.")
        return

    url = f"{BASE_URL}/latest?base={base}&symbols={target}"
    data = get_json(url)
    if data is None:
        print("Could not get the rate. Check the currency codes and try again.")
        return

    rate = data["rates"][target]
    result = currency_converter(amount, rate)
    print(f"{amount:,.2f} {base} = {result:,.2f} {target} "
          f"(rate {rate:.4f}, from {data['date']})")


def main():                                                    
    while True:
        print()
        print("=== FX Explorer ===")
        print("1. List currencies")
        print("2. Convert an amount")
        print("3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            list_currencies()
        elif choice == "2":
            convert_amount()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option, please choose 1, 2 or 3.")


if __name__ == "__main__":                                        
    main()