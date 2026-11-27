print("Welcome to Jays Bakery")
print()

menu = ['Pizza', 'Ramen', 'Chocolate chip cookies', 'Dumplings', 'Tacos']
price = [90.99, 139.99, 59.99, 99.99, 69.99]

print('ITEM', 'PRICE(INR), excl Tax', sep='\t\t\t')

for kk in range(len(menu)):
    print(str(kk + 1) + '.' + menu[kk], price[kk], sep='\t\t')
    print()

shopping_complete = 0

shopping_cart = []
shopping_quant = []

while shopping_complete == 0:

    try:
        order = int(input('Enter 1 to 5 to select an item, 6 to proceed to checkout.\n'))
    except ValueError:
        print("Please enter a valid number.")
        continue

    if 1 <= order <= 5:

        # User wants to purchase something.
        print('You selected', menu[order - 1])

        try:
            quant = int(input('How many units do you wish to purchase?\n'))
        except ValueError:
            print("Please enter a valid quantity.")
            continue

        if quant <= 0:
            print("Quantity must be greater than zero.")
            continue

        # Add the item to the shopping cart.
        # List 1: Shopping Cart items
        # List 2: Quantity

        if menu[order - 1] in shopping_cart:
            idx = shopping_cart.index(menu[order - 1])
            shopping_quant[idx] += quant

        else:
            shopping_cart.append(menu[order - 1])
            shopping_quant.append(quant)

        print('Added to shopping cart:', quant, 'units of', menu[order - 1])

    elif order == 6:

        if len(shopping_cart) == 0:
            print("Your shopping cart is empty. Please select an item first.")
        else:
            shopping_complete = 1

    else:
        print("Sorry, that was not a valid input.")


# Show the shopping cart.

print()
print('Your Shopping Cart:')

grand_tot = 0.0

print('ITEM', 'QUANT', 'UNIT PRICE', 'TOTAL', sep='\t\t\t')

for kk in range(len(shopping_cart)):
    idx = menu.index(shopping_cart[kk])
    unit_price = price[idx]
    tot_price = round(unit_price * shopping_quant[kk], 2)

    grand_tot += tot_price

    print(shopping_cart[kk], shopping_quant[kk],
          unit_price, tot_price, sep='\t\t\t')

grand_tot = round(grand_tot, 2)

print()
print('Your total order is (INR)', grand_tot)
print()

# Calculate the next ₹500 milestone

next_500 = 500 * (grand_tot // 500 + 1)
gap_500 = next_500 - grand_tot

print('If you purchase for (INR)', next_500,
      'you will get a 10% discount')

discount_wanted = input('Would you like to take this offer? (Y/N): ').upper()

add_quant = []

if discount_wanted == 'Y':

    print('You have the following options\n')

    for kk in range(len(menu)):

        # Calculate the minimum additional quantity needed
        # to reach the next ₹500 milestone.
        import math

        add_quant.append(math.ceil(gap_500 / price[kk]))

        print(str(kk + 1) + '. Add', menu[kk],
              str(add_quant[kk]), 'units')

    try:
        add_on = int(input('Please indicate your preference (1-5):\n'))
    except ValueError:
        print("Invalid selection. No additional items added.")
        add_on = 0

    if 1 <= add_on <= 5:

        if menu[add_on - 1] in shopping_cart:

            idx = shopping_cart.index(menu[add_on - 1])
            shopping_quant[idx] += add_quant[add_on - 1]

        else:
            shopping_cart.append(menu[add_on - 1])
            shopping_quant.append(add_quant[add_on - 1])

        print('Shopping cart updated')
        print('Proceed to checkout')

    else:
        print("Invalid selection. Proceeding without additional items.")

elif discount_wanted == 'N':

    print('Proceed to checkout')

else:
    print("Invalid response. Proceeding without discount.")


# Display the updated shopping cart

print()
print('Your Updated Shopping Cart:')

grand_tot = 0.0

print('ITEM', 'QUANT', 'UNIT PRICE', 'TOTAL', sep='\t\t\t')

for kk in range(len(shopping_cart)):

    idx = menu.index(shopping_cart[kk])
    unit_price = price[idx]

    tot_price = round(unit_price * shopping_quant[kk], 2)
    grand_tot += tot_price

    print(shopping_cart[kk], shopping_quant[kk],
          unit_price, tot_price, sep='\t\t\t')

grand_tot = round(grand_tot, 2)

print()

# Discount and tax rates

dct_rate = 10.0
tax_rate = 10.0

if discount_wanted == 'Y' and 1 <= add_on <= 5:
    discount = round(dct_rate / 100.0 * grand_tot, 2)
else:
    discount = 0.0

tax = round(tax_rate / 100.0 * (grand_tot - discount), 2)

# Final bill

print('Your total order is (INR)', grand_tot)
print('Discount (10%) is (INR)', discount)

print('Your order value, after discount is (INR)',
      round(grand_tot - discount, 2))

print('Tax (10%) is (INR)', tax)

print('Total you have to pay (INR)',
      round(grand_tot - discount + tax, 2))

print()
print('Thanks for shopping at Jays Bakery')
print('Bye')