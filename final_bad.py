
import json
from datetime import date

# list for expenses
data = []

# open the file and get saved data
try:
    with open("expenses.json", "r", encoding="utf-8") as file:
        data = json.load(file)
except:
    data = []

# keep showing menu
while True:
    print("\n1 Add  2 View  3 Total  4 Exit")
    choice = input("Choice: ")

    # add new expense
    if choice == "1":
        n = input("Description: ")
        c = input("Category: ")
        a = input("Amount: ")

        # check the amount
        try:
            a = float(a)

            if a <= 0:
                print("Wrong amount.")
                continue

            # check if information is empty
            if n == "" or c == "":
                print("Missing information.")
                continue

            # save the new expense in the list
            data.append({
                "description": n,
                "category": c,
                "amount": a,
                "date": str(date.today())
            })

        
            # write data to the file
            with open("expenses.json", "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4)

            print("Added.")

        except:
            print("Error.")

    # show all expenses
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

    # calculate total money
    elif choice == "3":
        total = 0

        for x in data:
            total = total + x["amount"]

        print("Total expenses:", total)

    # close the program
    elif choice == "4":
        break

    else:
        print("Wrong choice.")
