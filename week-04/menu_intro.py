while True:
    print("\n=== MENU ===")
    print("1. Ebitda Calculator")
    print("2. FX Conversor")
    print("3. Exit")

    option = input("Choose an option: ")

    if option == "1":
        revenue_input = float(input("Revenue (mill): "))
        cost_input = float(input("Costs (mill): "))
        if revenue_input <= 0:
            print("Revenue must be positive")
        else:
            ebitda = revenue_input - cost_input
            margin_ebitda = ebitda / revenue_input
            print(f"Ebitda: €{ebitda:,.2f}")
            print(f"Ebitda margin: {margin_ebitda:.1%}")
    elif option == "2":
        rate = 1.1
        amount_input = float(input("Amount: "))
        currency = input("Currency (EUR / USD): ").strip().upper()
        if currency == "USD":
            eur_amount = amount_input / rate
            print(f"Your new amount is: €{eur_amount:,.2f}")
        elif currency == "EUR":
            usd_amount = amount_input * rate
            print(f"Your new amount is: ${usd_amount:,.2f}")
        else:
            print("Enter a valid currency")

    elif option == "3":
        print("Goodbye!")
        break
    else:
        print("Invalid option, try again.")