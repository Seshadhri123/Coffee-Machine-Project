MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
    "money": 0,
}
def resource_checker(choice):
    choices = choice
    if resources["water"] < MENU[choices]["ingredients"]["water"]:
        print("Sorry there is not enough water " )
        return False
    elif choice != "espresso" and resources["milk"] < MENU[choices]["ingredients"]["milk"] :
        print("Sorry there is not enough milk " )
        return False
    elif resources["coffee"] < MENU[choices]["ingredients"]["coffee"]:
        print("Sorry there is not enough coffee")
        return False
    else:
        return True


def coins(required_coins):
    print("Please Enter the Coins")
    quaters = float(input("How many quarters? "))
    dimes = float(input("How many dimes? "))
    nickles = float(input("How many nickles? "))
    pennies = float(input("How many pennies? "))
    Total_money = (quaters * 0.25 + dimes *0.1 + nickles * 0.05 + pennies * 0.01)
    change = Total_money - required_coins
    print(f"The total money entered is {Total_money:.2f}")

    return change

def coffeemaker(choice):
    if choice == "espresso":
        resources["coffee"] = resources["coffee"] - MENU[choice]["ingredients"]["coffee"]
        resources["water"] = resources["water"] - MENU[choice]["ingredients"]["water"]
        print("Here is your espresso")
    elif choice == "latte":
        resources["coffee"] = resources["coffee"] - MENU[choice]["ingredients"]["coffee"]
        resources["water"] = resources["water"] - MENU[choice]["ingredients"]["water"]
        resources["milk"] = resources["milk"] - MENU[choice]["ingredients"]["milk"]
        print("Here is your latte")
    elif choice == "cappuccino":
        resources["coffee"] = resources["coffee"] - MENU[choice]["ingredients"]["coffee"]
        resources["water"] = resources["water"] - MENU[choice]["ingredients"]["water"]
        resources["milk"] = resources["milk"] - MENU[choice]["ingredients"]["milk"]
        print("Here is your cappuccino")

Program = True
while Program == True:
    changes = 0
    choice = input("What would you like? (espresso/latte/cappuccino):").lower()
    if choice == "espresso":
        if resource_checker("espresso") == True:
            required_coins = MENU["espresso"]["cost"]
            changes = changes + coins(required_coins)
            if changes < 0:
                print("Sorry this is not enough ")
                print("The required coins is: ", required_coins)
            elif changes >= 0:
                resources["money"] += required_coins
                print(f"The change is {changes:.2f}")
                coffeemaker(choice)

    elif choice == "latte":
        if resource_checker("latte") == True:
            required_coins = MENU["latte"]["cost"]
            changes = changes + coins(required_coins)
            if changes < 0:
                print("Sorry this is not enough ")
                print("The required coins is: ", required_coins)
            elif changes >= 0:
                resources["money"] += required_coins
                print(f"The change is {changes:.2f}")
                coffeemaker(choice)
    elif choice == "cappuccino":
        if resource_checker("cappuccino") == True:
            required_coins = MENU["cappuccino"]["cost"]
            changes = changes + coins(required_coins)
            if changes < 0:
                print("Sorry this is not enough ")
                print("The required coins is: ", required_coins)
            elif changes >= 0:
                resources["money"] += required_coins
                print(f"The change is {changes:.2f}")
                coffeemaker(choice)
    elif choice == "report":
        print(resources["water"],"ml")
        print(resources["milk"],"ml")
        print(resources["coffee"],"mg")
        print(f"{resources['money']:.2f}")
    elif choice == "off":
        Program = False
    else:
        print("Sorry this is not the right input")


 
