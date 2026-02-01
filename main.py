from beverages_data import beverages

# Creating the machine ingredients stock:
machine_milk = 500 # in ml
machine_water = 1000 # in ml
machine_coffee = 100 # in g

def resources():
    print(f"Machine resources left:\nWater: {machine_water} ml\nCoffee: {machine_coffee} g\nMilk: {machine_milk} ml")
    return


def payment(beverage_name):
    if beverage_name != "resources":
        if beverage_name == "espresso":
            index = 0
        elif beverage_name == "latte":
            index = 1
        elif beverage_name == "capuccino":
            index = 2
        else:
            print("")
            return
        inserted_pennys = 0.01 * float(input("Please insert the quantity of pennys (1c): "))
        inserted_nickes = 0.05 * float(input("Please insert the quantity of nickes (5c): "))
        inserted_dimes = 0.1 * float(input("Please insert the quantity of dimes (10c): "))
        inserted_quarters = 0.25 * float(input("Please insert the quantity of quarters (25c): "))
        total_dollars_inserted = inserted_pennys+inserted_nickes+inserted_dimes+inserted_quarters
        beverage_price = beverages[index]["price"]
        if total_dollars_inserted >= beverage_price:
            print(f"Your change is ${total_dollars_inserted-beverage_price}")
            print("Here is your drink!")
        else:
            print(f"The money is insufficient, pay more ${beverage_price - total_dollars_inserted} to get you drink")

def select_beverage(user_beverage):
    global machine_coffee
    global machine_milk
    global machine_water
    if user_beverage != "resources":
        if user_beverage == "espresso":
            index = 0
        if user_beverage == "latte":
            index = 1
        if user_beverage == "capuccino":
            index = 2
        machine_water -= beverages[index]["water"]
        machine_coffee -= beverages[index]["coffee"]
        machine_milk -= beverages[index]["milk"]
        return user_beverage
    else:
        resources()


def in_operation():
    while True:
        command = str(input("What would you like to drink? [espresso] [latte] [capuccino] [resources*] : "))
        if command == "off":
            print("Machine off. To turn it back on, restart the program.")
            break
        payment(select_beverage(command))

in_operation()