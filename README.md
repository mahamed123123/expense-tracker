# Expense Tracker

A Python program that tracks income, expenses, and spending. Each entry has a date, an amount, a category, and a short description. The summary shows how much money is left and lists expense categories from highest to lowest spending.

## Run it

Install Python 3.8 or newer, open a terminal in the folder containing the program, and run:

```sh
python expense_tracker.py
```

On a Mac or Linux system where Python 3 is called `python3`, use `python3 expense_tracker.py`. The program uses only the Python standard library.

## Try a short example

1. Choose **1 Add income** and enter `120`, `work`, and `Saturday shift`.
2. Choose **2 Add expense** and enter `18.75`, `food`, and `Groceries`.
3. Add a second expense for `5.50` in `transit` with the description `Bus fare`.
4. Choose **4 Summary**. Starting from an empty ledger, the two purchases total **$24.25** and leave **$95.75**.
5. Choose **5 Exit**, run the program again, and choose **3 History** to see the saved entries.

## Implementation challenges

**Keeping the balance accurate.** Small purchases make rounding errors easy to miss. The program converts each dollar amount to whole cents before adding or subtracting. Entering `5.555` brings back the amount prompt so the user can correct the entry before it reaches the ledger.

**Preserving transaction details.** A description such as `bread, milk` contains the same character CSV uses between columns. Python’s CSV writer handles the quoting, and its reader restores the full description when the tracker opens again.

**Grouping expenses consistently.** The tracker strips spaces and normalizes case so that `Food` and `food` appear in one category. The summary calculates category totals from the saved transactions, so there is only one set of records to maintain.

## Data and scope

Transactions are saved in `transactions.csv` beside the script. Keep that file on your computer when sharing the code. The balance and category breakdown cover the entire ledger. Monthly summaries and category budgets remain possible extensions from the original proposal.
