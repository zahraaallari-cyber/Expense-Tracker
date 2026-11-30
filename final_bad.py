
import json
from datetime import date

data = []

try:
    with open("expenses.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except:
    data = []

while True:
    print("\n1 Add  2 View  3 Total  4 Exit")
    choice = input("Choice: ")

    if choice == "1":
        n = input("Description: ")
        c = input("Category: ")
        a = input("Amount: ")

        try:
            a = float(a)

            if a <= 0:
                print("Wrong amount.")
                continue

            if n == "" or c == "":
                print("Missing information.")
                continue

            data.append({
                "description": n,
                "category": c,
                "amount": a,
                "date": str(date.today())
            })

            with open("expenses.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            print("Added.")

        except:
            print("Error.")

    elif choice == "2":
        total = 0

        for x in data:
            print(
                x["date"],
                x["category"],
                x["description"],
                x["amount"]
            )
            total = total + x["amount"]

        print("Total:", total)

    elif choice == "3":
        total = 0

        for x in data:
            total = total + x["amount"]

        print("Total expenses:", total)

    elif choice == "4":
        break

    else:
        print("Wrong choice.")
