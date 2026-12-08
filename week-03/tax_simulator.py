# Hasta 20.000 € → 10%
# De 20.000 a 50.000 € → 20%
# Más de 50.000 € → 30%

tranche_01 = 20000
tranche_02 = 50000

rate_01 = 0.10
rate_02 = 0.20
rate_03 = 0.30

income_input = float(input("income: "))

if income_input <= 0:
    print ("No payments needed")
else:
    if income_input <= tranche_01:
        tax = income_input * rate_01
    elif income_input < tranche_02:
        tax = (tranche_01 * rate_01) + ((income_input - tranche_01)* rate_02)
    else:
        tax = (tranche_01 * rate_01) + (((tranche_02-tranche_01)* rate_02)+((income_input-tranche_02)*rate_03))

    effective_rate = tax / income_input
    print (f"Payment: €{tax:,.0f}")
    print(f"Effective rate: {effective_rate:.1%}")