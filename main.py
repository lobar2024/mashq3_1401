# 33. VALYUTA KONVERTORI
rates = {
    "USD": 12500,
    "EUR": 13500,
    "RUB": 140
}

amount = float(input())
frm = input()
to = input()

uzs = amount * rates[frm]
print(uzs / rates[to])
