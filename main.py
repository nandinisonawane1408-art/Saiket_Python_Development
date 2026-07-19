exchange_rates = {
    "USD": 86.0,
    "EUR": 99.0,
    "GBP": 114.0
}

print("===== Currency Converter =====")
print("Available Currencies: USD, EUR, GBP")

currency = input("Enter currency: ").upper()

if currency in exchange_rates:
    amount = float(input("Enter amount: "))
    converted = amount * exchange_rates[currency]

    print(f"\n{amount} {currency} = ₹{converted:.2f}")

else:
    print("Invalid Currency")