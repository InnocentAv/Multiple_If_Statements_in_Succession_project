print("Welcome to the rollercoaster!")
height = int(input("Please enter your height in centimeters: "))
bill = 0


if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("Please enter your age: "))
    if age < 12:
        bill = 5
        print(f"Child tickets are ${bill}.")
    elif age <= 18:
        bill = 7
        print(f"Young tickets are ${bill}.")
    elif age >= 45 and age < 55:
        print("Everything is going to be ok. Have a free ride on us!")
    else:
        bill = 12
        print(f"Adult tickets are ${bill}.")
    want_photo = input("Would you like to take the photo? Y or N. ")
    if want_photo == "Y":
        bill += 3
    print(f"Your total bill is ${bill}.")
else:
    print("You can't ride the rollercoaster!")