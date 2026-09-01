import sys
from PyQt5 import uic
from PyQt5.QtWidgets import QApplication, QDialog


class Calculator(QDialog):

    def __init__(self):
        super().__init__()

        # Load UI file
        uic.loadUi("calculator.ui", self)

        # Store calculator expression
        self.expression = ""

        # -----------------------------
        # Number Buttons
        # -----------------------------

        self.zero_btn.clicked.connect(self.number_clicked)
        self.one_btn.clicked.connect(self.number_clicked)
        self.two_btn.clicked.connect(self.number_clicked)
        self.three_btn.clicked.connect(self.number_clicked)
        self.four_btn.clicked.connect(self.number_clicked)
        self.five_btn.clicked.connect(self.number_clicked)
        self.six_btn.clicked.connect(self.number_clicked)
        self.seven_btn.clicked.connect(self.number_clicked)
        self.eight_btn.clicked.connect(self.number_clicked)
        self.nine_btn.clicked.connect(self.number_clicked)
        self.double_zero_btn.clicked.connect(self.number_clicked)

        # -----------------------------
        # Operator Buttons
        # -----------------------------

        self.plus_btn.clicked.connect(self.operator_clicked)
        self.menus_btn.clicked.connect(self.operator_clicked)
        self.multi_btn.clicked.connect(self.operator_clicked)
        self.division_btn.clicked.connect(self.operator_clicked)

        # -----------------------------
        # Dot Button
        # -----------------------------

        self.dot_btn.clicked.connect(self.dot_clicked)

        # -----------------------------
        # Bracket Buttons
        # -----------------------------

        self.left_btn.clicked.connect(self.bracket_clicked)
        self.right_btn.clicked.connect(self.bracket_clicked)

        # -----------------------------
        # Clear Button
        # -----------------------------

        self.clear_btn.clicked.connect(self.clear_clicked)

        # -----------------------------
        # Equal Button
        # -----------------------------

        self.equal_btn.clicked.connect(self.equal_clicked)

    # =================================
    # Number Button Function
    # =================================

    def number_clicked(self):

        button = self.sender()

        number = button.text()

        self.expression += number

        self.output.setText(self.expression)

    # =================================
    # Operator Button Function
    # =================================

    def operator_clicked(self):

        button = self.sender()

        operator = button.text()

        self.expression += operator

        self.output.setText(self.expression)

    # =================================
    # Decimal Point Function
    # =================================

    def dot_clicked(self):

        self.expression += "."

        self.output.setText(self.expression)

    # =================================
    # Bracket Function
    # =================================

    def bracket_clicked(self):

        button = self.sender()

        bracket = button.text()

        self.expression += bracket

        self.output.setText(self.expression)

    # =================================
    # Clear Function
    # =================================

    def clear_clicked(self):

        self.expression = ""

        self.output.clear()

    # =================================
    # Equal / Calculate Function
    # =================================

    def equal_clicked(self):

        try:

            result = eval(self.expression)

            self.output.setText(str(result))

            self.expression = str(result)

        except ZeroDivisionError:

            self.output.setText("Cannot divide by 0")

            self.expression = ""

        except Exception:

            self.output.setText("Invalid")

            self.expression = ""


# =====================================
# Start Application
# =====================================

app = QApplication(sys.argv)

window = Calculator()

window.show()

sys.exit(app.exec_())