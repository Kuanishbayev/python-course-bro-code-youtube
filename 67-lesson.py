# PyQt5 labels

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My cool first GUI")
        self.setGeometry(100, 100, 500, 500)
        self.setWindowIcon(QIcon("stuff/task.png"))

        label = QLabel("Hello", self)
        label.setFont(QFont("Arial", 30))
        label.setGeometry(0, 0, 500, 100)
        label.setStyleSheet("color: #999; background-color: blue; font-weight: bold; font-style: italic;")

        # label.setAlignment(Qt.AlignTop) # Vertically top
        # label.setAlignment(Qt.AlignBottom) # Vertically bottom
        # label.setAlignment(Qt.AlignVCenter) # Vertically center

        # label.setAlignment(Qt.AlignRight) # Horizontally right
        # label.setAlignment(Qt.AlignHCenter) # Horizontally center
        # label.setAlignment(Qt.AlignLeft) # Horizontally left

        # label.setAlignment(Qt.AlignVCenter | Qt.AlignHCenter) # Horizontally and vertically center
        label.setAlignment(Qt.AlignCenter) # Horizontally and vertically center


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()