#Billing Engine

def calculate_bill(amount, tax_function):
    tax = tax_function(amount)
    total = amount + tax
    return total

def india_tax(amount):
    return amount * 0.18

def us_tax(amount):
    return amount * 0.10
bill1 = calculate_bill(1000, india_tax)
bill2 = calculate_bill(1000, us_tax)

print("India Bill:", bill1)
print("US Bill:", bill2)
