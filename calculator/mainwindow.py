import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from ui_form import Ui_MainWindow
import math


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)


        self.ui.zero.clicked.connect(self.buttonclick)

        self.ui.one.clicked.connect(self.buttonclick)
        self.ui.two.clicked.connect(self.buttonclick)
        self.ui.three.clicked.connect(self.buttonclick)
        self.ui.four.clicked.connect(self.buttonclick)
        self.ui.five.clicked.connect(self.buttonclick)
        self.ui.six.clicked.connect(self.buttonclick)

        self.ui.seven.clicked.connect(self.buttonclick)
        self.ui.eight.clicked.connect(self.buttonclick)
        self.ui.nine.clicked.connect(self.buttonclick)
        self.ui.add.clicked.connect(self.buttonclick)
        self.ui.sub.clicked.connect(self.buttonclick)
        self.ui.mul.clicked.connect(self.buttonclick)
        self.ui.div.clicked.connect(self.buttonclick)
        self.ui.dot.clicked.connect(self.buttonclick)
        self.ui.sqrt.clicked.connect(self.buttonclick)
        self.ui.square.clicked.connect(self.buttonclick)
        self.ui.openbr.clicked.connect(self.buttonclick)
        self.ui.closedbr.clicked.connect(self.buttonclick)
        self.ui.log.clicked.connect(self.buttonclick)



        self.ui.equal.clicked.connect(self.calculate)
        self.ui.clear.clicked.connect(self.clear)


    def buttonclick(self):
            button = self.sender()

            data = self.ui.display.toPlainText()
            data = data + button.text()
            self.ui.display.setPlainText(data)

    def calculate(self):



        try:
            data = self.ui.display.toPlainText()

            result = eval(
            data,
            {
                "__builtins__": None,
                "log10": math.log10
            }
            )

            result = round(result,10)

            self.ui.display.setPlainText(str(result))

        except Exception:
            self.ui.display.setPlainText("lol")

    def clear(self):
             self.ui.display.setPlainText(" ")















if __name__ == "__main__":
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())