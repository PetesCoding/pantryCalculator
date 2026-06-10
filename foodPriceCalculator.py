#! /usr/bin/env python3.12

from math import *
from numpy import * # type: ignore

### Food Price Calculation


# Future implementations :
#
#   Error Catching
#
#   Calories 


class FoodItem():
    priceIndicator = 0
    quantityPerBagIndicator = 0
    servingSizeIndicator = 0
    servingsEatenPerWeekIndicator = 0
    name = ""

    def __init__(self, name, price, quantity, servingSize, servingsEatenPerWeek):
        self.setPrice(price)
        self.setQuantity(quantity)
        self.setServingSize(servingSize)
        self.setServingsEatenPerWeek(servingsEatenPerWeek)
        self.setName(name)
    
    def setName(self, item):
        self.name = str(item)

    def setPrice(self, item):
        self.priceIndicator = float(item)

    def setQuantity(self, item):
        self.quantityPerBagIndicator = float(item)

    def setServingSize(self, item):
        self.servingSizeIndicator = float(item)

    def setServingsEatenPerWeek(self, item):
        self.servingsEatenPerWeekIndicator = float(item)

    def getName(self):
        return self.name

    def getPrice(self):
        return self.priceIndicator
    
    def getQuantity(self):
        return self.quantityPerBagIndicator
    
    def getServingSize(self):
        return self.servingSizeIndicator
    
    def getServingsEatenPerWeek(self):
        return self.servingsEatenPerWeekIndicator
    
    def restockDate(self):
        date = self.getQuantity() / (self.getServingSize() * self.getServingsEatenPerWeek())
        return round(date, 2)
    
Pantry = []

try:
    with open("Pantry_SaveFile.txt", "r") as file:
        for line in file:
            holder = []
            for i in line.split(", "):
                holder.append(i)
            foodItem = FoodItem(holder[0], holder[1], holder[2], holder[3], holder[4])
            Pantry.append(foodItem)
        print("\nSave File Found!\n")

except:
    pass

def main():
    option = input("""What would you like to do?
    - Add item
    - Check pantry
    - Check cost
    - Reset pantry
    - Check restock
    - Remove item
    - Save pantry\n""")

    if option == "Add item":
        foodItem = input("Input the name of the item\n")
        price = input("Input the price of the item\n")
        quantity = input("Input the amount of servings owned\n")
        servingSize = input("Input the amount of food items you eat per serving\n")
        servingsEatenPerWeek = input("Input the amount of times you eat this item per week\n")

        try:
            foodItem = FoodItem(foodItem, price, quantity, servingSize, servingsEatenPerWeek)
        except:
            print("Invalid input, item not added\n")

        Pantry.append(foodItem)
        main()

    elif option == "Check pantry":
        if Pantry == []:
            print("\nEmpty!\n")

        for item in Pantry:
            print(f"""
{item.getName()}:
    Price: $ {item.getPrice()}
    Quantity: {item.getQuantity()}
    Serving Size: {item.getServingSize()}
    Servings Eaten per Week: {item.getServingsEatenPerWeek()}\n""")
        main()

    elif option == "Check cost":
        priceHolder = 0
        option = input("Which price option would you like to check? (Total restock, Cost per year, Cost per month, Cost per week)\n")

        if option == "Total restock":
            for foodItem in Pantry:
                priceHolder += foodItem.getPrice()
            print(f"\n$ {round(priceHolder, 2)}\n")
        
        elif option == "Cost per year":
            for foodItem in Pantry:
                priceHolder += round((foodItem.getPrice() * floor(52 / (foodItem.getQuantity() / foodItem.getServingSize() / foodItem.getServingsEatenPerWeek()))), 2)
            print(f"\n$ {priceHolder}\n")

        elif option == "Cost per month":
            for foodItem in Pantry:
                priceHolder += round((foodItem.getPrice() * floor(4 / (foodItem.getQuantity() / foodItem.getServingSize() / foodItem.getServingsEatenPerWeek()))), 2)
            print(f"\n$ {priceHolder}\n")

        elif option == "Cost per week":
            for foodItem in Pantry:
                priceHolder += round((foodItem.getPrice() * floor(1 / foodItem.getQuantity() / foodItem.getServingSize() / foodItem.getServingsEatenPerWeek())), 2)
            print(f"\n$ {priceHolder}\n")

        else:
            print("Not an option\n")
        main()

    elif option == "Reset pantry":
        Pantry.clear()
        main()

    elif option == "Check restock":
        if Pantry == []:
            print("\nNothing to restock!\n")
            main()
        
        else:
            mostCurrent = 0
            counter = 0
            averageCounter = 0
            for item in Pantry:
                counter += 1
                averageCounter += item.restockDate()
                print(f"""
{item.getName()}:
    Retock Time : Every {item.restockDate()} Weeks\n""")
            mostCurrent = item.restockDate() if item.restockDate() < mostCurrent else None
            averageRestock = round((averageCounter / counter), 2)
            print(f"Most Current Restock Time : {mostCurrent} Weeks\n")
            print(f"Average Restock Time : {averageRestock} Weeks\n")
            main()

    elif option == "Remove item":
        option = input("Input the name of the item\n")
        isAnItem = False

        for item in Pantry:
            if str(option) == item.getName():
                isAnItem = True
                Pantry.remove(item)
                print(f"\n{item.getName()} removed!\n")

        if isAnItem == False:
            print("\nItem not in pantry\n")
        main()

    elif option == "Save pantry":
        try:
            with open("Pantry_SaveFile.txt", "w") as file:
                for item in Pantry:
                    file.write(f"{item.getName()}, {item.getPrice()}, {item.getQuantity()}, {item.getServingSize()}, {item.getServingsEatenPerWeek()}\n")
                print("\nPantry Saved!\n")

        except:
            with open("Pantry_SaveFile.txt","x") as file:
                for item in Pantry:
                    file.write(f"{item.getName()}, {item.getPrice()}, {item.getQuantity()}, {item.getServingSize()}, {item.getServingsEatenPerWeek()}\n")
                print("\nPantry Saved!\n")
        main()

    else:
        print("Not an option\n")
        main()

if __name__ == "__main__":
    try:
        main()
    except:
        print("\n*** Program exited ***\n")