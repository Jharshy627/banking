import csv
from pathlib import Path

from accounts import Account, SavingAccount


CSV_PATH = Path(__file__).with_name("accounts.csv")


def save_accounts(accounts: list[Account]) -> None:
    """Save the accounts to a CSV file."""
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["name", "type", "balance", "deposit_count"])

        for account in accounts:
            account_type = "Standard"
            deposit_count = 0

            if isinstance(account, SavingAccount):
                account_type = "Savings"
                deposit_count = account.get_deposit_count()

            writer.writerow([
                account.get_name(),
                account_type,
                f"{account.get_balance():.2f}",
                deposit_count,
            ])

def load_accounts() -> list[Account]:
    """Read the saved accounts."""
    accounts: list[Account] = []

    try:
        with open(CSV_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader, None)

            for name, account_type, balance, deposit_count in reader:
                if account_type == "Savings":
                    account = SavingAccount(name)
                    account.set_balance(float(balance))
                    account.set_deposit_count(int(deposit_count))
                elif account_type == "Standard":
                    account = Account(name, float(balance))
                else:
                    raise ValueError("Unknown account type.")

                accounts.append(account)
    except FileNotFoundError:
        return []

    return accounts