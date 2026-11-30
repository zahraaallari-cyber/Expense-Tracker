
import json
import tempfile
import unittest
from pathlib import Path

from final_clean import (
    Expense,
    ExpenseStorage,
    ExpenseStorageError,
    ExpenseTracker
)


class ExpenseTests(unittest.TestCase):

    def test_creates_valid_expense(self):
        expense = Expense("Lunch", "Food", 50)

        self.assertEqual(expense.description, "Lunch")
        self.assertEqual(expense.category, "Food")
        self.assertEqual(expense.amount, 50)

    def test_rejects_empty_description(self):
        with self.assertRaises(ValueError):
            Expense(" ", "Food", 50)

    def test_rejects_empty_category(self):
        with self.assertRaises(ValueError):
            Expense("Lunch", " ", 50)

    def test_rejects_zero_amount(self):
        with self.assertRaises(ValueError):
            Expense("Lunch", "Food", 0)

    def test_rejects_negative_amount(self):
        with self.assertRaises(ValueError):
            Expense("Lunch", "Food", -10)


class ExpenseStorageTests(unittest.TestCase):

    def test_saves_and_loads_expenses(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "test_expenses.json"
            storage = ExpenseStorage(file_path)

            original = Expense("Lunch", "Food", 50)
            storage.save([original])

            loaded = storage.load()

            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].description, "Lunch")
            self.assertEqual(loaded[0].amount, 50)

    def test_returns_empty_list_when_file_is_missing(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "missing.json"
            storage = ExpenseStorage(file_path)

            self.assertEqual(storage.load(), [])

    def test_rejects_invalid_json(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "broken.json"
            file_path.write_text("{invalid json", encoding="utf-8")

            storage = ExpenseStorage(file_path)

            with self.assertRaises(ExpenseStorageError):
                storage.load()


class ExpenseTrackerTests(unittest.TestCase):

    def test_calculates_total(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "total.json"
            storage = ExpenseStorage(file_path)
            tracker = ExpenseTracker(storage)

            tracker.add_expense("Lunch", "Food", 50)
            tracker.add_expense("Bus", "Transport", 20)

            self.assertEqual(tracker.calculate_total(), 70)

    def test_adds_expense_to_storage(self):
        with tempfile.TemporaryDirectory() as folder:
            file_path = Path(folder) / "saved.json"
            storage = ExpenseStorage(file_path)
            tracker = ExpenseTracker(storage)

            tracker.add_expense("Book", "Education", 100)

            loaded = storage.load()

            self.assertEqual(len(loaded), 1)
            self.assertEqual(loaded[0].description, "Book")


if __name__ == "__main__":
    unittest.main()
