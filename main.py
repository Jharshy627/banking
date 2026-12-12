from pathlib import Path
from controller import BankController
from PyQt6 import uic
from PyQt6.QtWidgets import QApplication


def main() -> None:
    """Open the app."""
    app = QApplication([])
    ui_path = Path(__file__).with_name("banking.ui")
    window = uic.loadUi(str(ui_path))
    controller = BankController(window)
    window.show()
    app.exec()


if __name__ == "__main__":
    main()