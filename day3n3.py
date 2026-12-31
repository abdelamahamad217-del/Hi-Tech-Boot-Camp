print("WELCOME TO PIZZA SHOP")

size = input("What size do you want? S, M, L: ").upper()
extra_sauce = input("Do you want extra sauce? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()


small_pizza = 15
medium_pizza = 20
large_pizza = 30

small_extra_sauce = 2
medium_large_extra_sauce = 3
extra_cheese_price = 1

if size == "S":
    total = small_pizza

    if extra_sauce == "Y":
        total += small_extra_sauce

elif size == "M":
    total = medium_pizza

    if extra_sauce == "Y":
        total += medium_large_extra_sauce

elif size == "L":
    total = large_pizza

    if extra_sauce == "Y":
        total += medium_large_extra_sauce

else:
    print("Invalid pizza size!")
    total = 0


if total > 0 and extra_cheese == "Y":
    total += extra_cheese_price

if total > 0:
    print("YOUR ORDER is succussfully Submitted")
    print(f"Pizza size: {size}")
    print(f"Extra sauce: {extra_sauce}")
    print(f"Extra cheese: {extra_cheese}")
    print(f"Total bill: ${total}")
    print("Thank you for ordering!")