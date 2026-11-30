
import json
import math
from datetime import date
from pathlib import Path


class ExpenseStorageError(Exception):
    """Raised when expense data cannot be loaded or saved."""


class Expense:
    def __init__(self, description, category, amount, expense_date=None):
        # Remove unnecessary spaces from user input
        description = description.strip()
        category = category.strip()

         # Validate required expense information
        if not description:
            raise ValueError("Description cannot be empty.")

        if not category:
            raise ValueError("Category cannot be empty.")
        
        # Ensure the amount is a valid positive number
        if not math.isfinite(amount) or amount <= 0:
            raise ValueError("Amount must be a positive number.")

        self._description = description
        self._category = category
        self._amount = amount
        self._date = expense_date or str(date.today())

    # Provide read-only access to expense attributes
    @property
    def description(self):
        return self._description

    @property
    def category(self):
        return self._category

    @property
    def amount(self):
        return self._amount

    @property
    def date(self):
        return self._date

    def to_dict(self):
        
        return {
            "description": self.description,
            "category": self.category,
            "amount": self.amount,
            "date": self.date
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            description=data["description"],
            category=data["category"],
            amount=float(data["amount"]),
            expense_date=data["date"]
        )


class ExpenseStorage:
    def __init__(self, file_name="expenses.json"):
        self._file_path = Path(file_name)

    def load(self):
        # Return an empty list if the storage file does not exist
        if not self._file_path.exists():
            return []

        try:
            # Read and decode the JSON file
            content = self._file_path.read_text(encoding="utf-8")
            records = json.loads(content)

            # Make sure the file contains a list of expense records
            if not isinstance(records, list):
                raise ExpenseStorageError(
                    "Expense file must contain a JSON list."
                )

            expenses = []


            # Convert each stored record into an Expense object
            for index, record in enumerate(records, start=1):
                try:
                    expenses.append(Expense.from_dict(record))
                except (ValueError, KeyError, TypeError) as error:
                    raise ExpenseStorageError(
                        f"Invalid expense record at row {index}: {error}"
                    ) from error

            return expenses

        except json.JSONDecodeError as error:
            # Handle invalid JSON content
            raise ExpenseStorageError(
                "Expense file contains invalid JSON."
            ) from error

        except OSError as error:
             # Handle file reading problems
            raise ExpenseStorageError(
                f"Could not read expense file: {error}"
            ) from error

    def save(self, expenses):
        # Convert expense objects into dictionaries before saving
        records = [expense.to_dict() for expense in expenses]

        try:
            content = json.dumps(records, indent=4)
            self._file_path.write_text(content, encoding="utf-8")

        except OSError as error:
            raise ExpenseStorageError(
                f"Could not save expense file: {error}"
            ) from error


class ExpenseTracker:
    def __init__(self, storage):
        self._storage = storage

        # Load existing expenses when the tracker is created
        self._expenses = storage.load()

    def add_expense(self, description, category, amount):
        expense = Expense(description, category, amount)
        updated_expenses = self._expenses + [expense]

        # Save the updated list before replacing the current records
        self._storage.save(updated_expenses)
        self._expenses = updated_expenses

    def get_expenses(self):
        return list(self._expenses)

    def calculate_total(self):
        return sum(
            expense.amount for expense in self._expenses
        )


class ExpenseApp:
    def __init__(self, tracker):
        self._tracker = tracker

    def run(self):
        while True:
            self._show_menu()
            choice = input("Choice: ").strip()

            try:
                if choice == "1":
                    self._add_expense()

                elif choice == "2":
                    self._show_expenses()

                elif choice == "3":
                    self._show_total()

                elif choice == "4":
                    print("Goodbye.")
                    break

                else:
                    print("Choose a number from 1 to 4.")


            # Display validation and storage errors without stopping the menu
            except (ValueError, ExpenseStorageError) as error:
                print(f"Error: {error}")

    def _show_menu(self):
        print("\n1 Add expense")
        print("2 View expenses")
        print("3 Show total")
        print("4 Exit")

    def _add_expense(self):
        description = input("Description: ")
        category = input("Category: ")
        amount = float(input("Amount: "))

        self._tracker.add_expense(
            description,
            category,
            amount
        )

        print("Expense added successfully.")

    def _show_expenses(self):
        expenses = self._tracker.get_expenses()


        # Check whether there are any records to display
        if not expenses:
            print("No expenses found.")
            return

        # Display each expense with its date and amount
        for expense in expenses:
            print(
                f"{expense.date} | {expense.category} | "
                f"{expense.description} | {expense.amount:.2f} TL"
            )

    def _show_total(self):
        total = self._tracker.calculate_total()
        print(f"Total expenses: {total:.2f} TL")


def main():
    try:

        # Create the storage, business logic, and user interface objects
        storage = ExpenseStorage()
        tracker = ExpenseTracker(storage)
        app = ExpenseApp(tracker)
        app.run()

    except ExpenseStorageError as error:
        # Handle storage errors that prevent the application from starting
        print(f"Application could not start: {error}")


# Execute the application only when this file is run directly
if __name__ == "__main__":
    main()
