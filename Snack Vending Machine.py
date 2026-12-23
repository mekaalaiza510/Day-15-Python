def change(payment, price):
    return payment - price

price = 1

print(f"\nOne bag of snacks are ${price}.")

while True:
    try:
        amount = round(float(input("\nEnter how many bags of snacks you want here: ")))
        total_price = amount * price
    except ValueError:
        print("\nError: Invalid value.")
        continue

    break

payment = 0

while True:
    try:
        if payment >= total_price:
            break
        else:
            payment += round(float(input("\nEnter your payment amount in dollars here: ")), 2)
    except ValueError:
        print("\nError: Invalid value.")
        continue

leftover = change(payment, price)

if change != 0:
    print(f"\nYou have ${leftover} left.")

print("\nThank you for visiting!")

print("\nProgram Terminated.\n")