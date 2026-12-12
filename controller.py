from PyQt6.QtWidgets import QWidget
from accounts import Account, SavingAccount
from storage import load_accounts, save_accounts
import math

class BankController:
    """Run the banking screen."""

    def __init__(self, window: QWidget) -> None:
        """Set up the buttons."""
        self.window = window
        self.window.loginButton.clicked.connect(self.login)
        self.window.logoutButton.clicked.connect(self.logout)
        self.accounts: list[Account] = []
        self.window.standardButton.setChecked(True)
        self.window.openButton.clicked.connect(self.open_account)
        self.window.accountBox.currentIndexChanged.connect(self.show_balance)
        self.window.depositButton.clicked.connect(self.deposit)
        self.window.withdrawButton.clicked.connect(self.withdraw)
        try:
            self.accounts = load_accounts()
        except (OSError, ValueError):
            self.window.statusLabel.setText("Could not load saved accounts.")
            return

        for account in self.accounts:
            account_type = "Standard"
            if isinstance(account, SavingAccount):
                account_type = "Savings"

            self.window.accountBox.addItem(
                f"{account.get_name()} - {account_type}"
            )

    def login(self) -> None:
        """Open the banking screen."""
        name = self.window.loginName.text().strip()

        if name == "":
            self.window.statusLabel.setText("Enter your login name.")
            return

        self.window.statusLabel.clear()
        self.window.pages.setCurrentWidget(self.window.bankPage)

    def logout(self) -> None:
        """Go back to the login screen."""
        self.window.loginName.clear()
        self.window.holderName.clear()
        self.window.amountInput.clear()
        self.window.statusLabel.clear()
        self.window.pages.setCurrentWidget(self.window.loginPage)

    def open_account(self) -> None:
        """Open a standard or savings account."""
        name = self.window.holderName.text().strip()

        if name == "":
            self.window.statusLabel.setText("Enter an account holder name.")
            return

        if self.window.savingsButton.isChecked():
            account = SavingAccount(name)
            account_type = "Savings"
        else:
            account = Account(name)
            account_type = "Standard"

        self.accounts.append(account)
        self.window.accountBox.addItem(f"{name} - {account_type}")
        self.window.accountBox.setCurrentIndex(len(self.accounts) - 1)
        self.window.holderName.clear()
        self.save_changes("Account opened.")

    def show_balance(self, index: int) -> None:
        """Show the account balance."""
        if index < 0:
            self.window.balanceLabel.setText("Select an account.")
            return

        balance = self.accounts[index].get_balance()
        self.window.balanceLabel.setText(f"Balance: ${balance:.2f}")

    def deposit(self) -> None:
        """Add money to the selected account."""
        index = self.window.accountBox.currentIndex()

        if index < 0:
            self.window.statusLabel.setText("Select an account first.")
            return

        try:
            amount = float(self.window.amountInput.text())
        except ValueError:
            self.window.statusLabel.setText("Enter a number, such as 25.00.")
            return

        if not math.isfinite(amount) or amount <= 0:
            self.window.statusLabel.setText("Enter an amount over $0.")
            return

        self.accounts[index].deposit(amount)
        self.show_balance(index)
        self.window.amountInput.clear()
        self.save_changes("Deposit complete.")

    def withdraw(self) -> None:
        """Take money out of the selected account."""
        index = self.window.accountBox.currentIndex()

        if index < 0:
            self.window.statusLabel.setText("Select an account first.")
            return

        try:
            amount = float(self.window.amountInput.text())
        except ValueError:
            self.window.statusLabel.setText("Enter a number, such as 25.00.")
            return

        if not math.isfinite(amount) or amount <= 0:
            self.window.statusLabel.setText("Enter an amount over $0.")
            return

        if not self.accounts[index].withdraw(amount):
            self.window.statusLabel.setText("That amount is too high.")
            return

        self.show_balance(index)
        self.window.amountInput.clear()
        self.save_changes("Withdrawal complete.")

    def save_changes(self, message: str) -> None:
        """Save the accounts and show a message confirming."""
        try:
            save_accounts(self.accounts)
        except OSError:
            self.window.statusLabel.setText("Could not save accounts to CSV.")
        else:
            self.window.statusLabel.setText(message)