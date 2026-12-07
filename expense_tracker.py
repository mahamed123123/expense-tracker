"""A small terminal ledger. Run with Python 3."""
import csv
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

LEDGER = Path(__file__).with_name("transactions.csv")
FIELDS = ["date", "type", "amount", "category", "description"]


def cents(value):
    if not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,2})?", value):
        raise ValueError("Enter a positive amount with up to two decimal places.")
    whole, _, fraction = value.partition(".")
    result = int(whole) * 100 + int(fraction.ljust(2, "0"))
    if result == 0:
        raise ValueError("Amount must be greater than zero.")
    return result


def money(value):
    return f"{'-' if value < 0 else ''}${abs(value) // 100:,}.{abs(value) % 100:02d}"


def load():
    if not LEDGER.exists():
        return []
    with LEDGER.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file, strict=True)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected CSV header.")
        rows = list(reader)
        for row in rows:
            if None in row or None in row.values() or row["type"] not in ("income", "expense"):
                raise ValueError("Invalid transaction row.")
            date.fromisoformat(row["date"])
            cents(row["amount"])
        return rows


def add(kind):
    while True:
        amount = input("Amount ($): ").strip()
        try:
            cents(amount)
            break
        except ValueError as error:
            print(error)
    category = input("Category: ").strip().casefold() or "other"
    description = input("Description: ").strip()
    with LEDGER.open("a+", newline="", encoding="utf-8") as file:
        file.seek(0, 2)
        writer = csv.writer(file)
        if file.tell() == 0:
            writer.writerow(FIELDS)
        writer.writerow([date.today().isoformat(), kind, amount, category, description])
    print(f"Saved {kind} of {money(cents(amount))}.")


def summary(rows):
    income = 0
    spending = defaultdict(int)
    for row in rows:
        amount = cents(row["amount"])
        if row["type"] == "income":
            income += amount
        else:
            spending[row["category"]] += amount
    spent = sum(spending.values())
    print(f"Income     {money(income)}\nExpenses   {money(spent)}\nBalance    {money(income - spent)}")
    for category, amount in sorted(spending.items(), key=lambda item: -item[1]):
        print(f"  {category:<16} {money(amount)}")


def main():
    print("Expense Tracker")
    while True:
        rows = load()
        print("\n1 Add income   2 Add expense   3 History   4 Summary   5 Exit")
        choice = input("Choose: ").strip()
        if choice in ("1", "2"):
            add("income" if choice == "1" else "expense")
        elif choice == "3":
            if not rows:
                print("No transactions yet.")
            for row in rows:
                print(row["date"], row["type"], money(cents(row["amount"])),
                      row["category"], row["description"], sep=" | ")
        elif choice == "4":
            summary(rows)
        elif choice == "5":
            break
        else:
            print("Choose a number from 1 to 5.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nExiting.")
    except (OSError, ValueError, csv.Error) as error:
        raise SystemExit(f"Could not use {LEDGER.name}: {error}")
