exchange_rate = 1.15

try:
    quantity = float(input("Introduce a quantity: "))
    currency = input("Introduce the currency (EUR/USD): ").strip().upper()
    
    if quantity <= 0:
        print("Quantity must be positive")
    else:

        if currency == "EUR":
            amount_usd = quantity * exchange_rate
            print(f"Your total amount: ${amount_usd:,.2f}")
        elif currency == "USD":
            amount_eur = quantity / exchange_rate
            print(f"Your total amount: €{amount_eur:,.2f}")
        else:
            print("Enter a valid currency.")
except ValueError:
    print("Enter a valid amount")
