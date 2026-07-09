def display_menu():
    print("\nTaco Place Menu")
    print("1. Taco")
    print("2. Burrito")
    print("3. Nachos")
    print("4. Soft Drink")
    print("5. Quit")

def get_price(choice):
    if choice == 1:
        return 3.50
    elif choice == 2:
        return 5.25
    elif choice == 3:
        return 4.75
    elif choice == 4:
        return 3.95
    elif choice == 5:
        return 0
def get_item_name(choice):
    if choice == 1:
        return "Taco"
    elif choice == 2:
        return "Burrito"
    elif choice == 3:
        return "Nachos"
    elif choice == 4:
        return "Drink"

print("Welcome to Taco Place! Please view the menu below and make a selection.")

orderlist = []
total = 0

while True:
    display_menu()

    choice = int(input("\nEnter your choice: "))
    print(f"User entered: {choice}")

    if choice == 5:
        break

    elif choice in [1, 2, 3, 4]:
        item = get_item_name(choice)
        price = get_price(choice)

        orderlist.append(item)
        total += price

        print(f"You selected a {item}")

    else:
        print("Invalid Selection. Please try again.")

if len(orderlist) > 0:
    print("\nYou ordered a")
    print(" and a ".join(item.lower() for item in orderlist))
    print(f"Your total is ${total:.2f}")

else:
    print("\nNo items were ordered.")