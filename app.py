import sys
from PyQt6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QPushButton, 
    QVBoxLayout, 
    QLabel,
    QTextEdit,
    QWidget
)

# 1. Define the Second Window class
class SecondWindow(QMainWindow):
    def __init__(self, text):
        super().__init__()
        self.setWindowTitle("Second Window")
        self.setGeometry(200, 200, 300, 200)

        label = QLabel(text, self)
        label.move(50, 50)

# 2. Define the Main Window class
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Main Window")
        self.setGeometry(100, 100, 400, 300)

        # Create the widgets
        self.label = QLabel("Enter text below:", self)
        self.text_input = QTextEdit(self)

        # Button to open the new window
        self.button = QPushButton("Translate")
        self.button.clicked.connect(lambda: self.translate_text(self.text_input.toPlainText()))
        
        # Set up the layout
        container = QWidget()
        my_layout = QVBoxLayout()
        self.setCentralWidget(container)
        container.setLayout(my_layout)
        my_layout.addWidget(self.label)
        my_layout.addWidget(self.text_input)
        my_layout.addWidget(self.button)

        # Keep a reference to the second window
        # Initialize to None or a list if multiple instances are needed
        self.second_window = None

    def translate_text(self, text):
        # Create a new instance if one doesn't exist (persistent window)
        if self.second_window is None:
            self.second_window = SecondWindow(text)
            self.second_window.show()
        else:
            # If it already exists, just show it (calling show() on visible window has no effect)
            self.second_window.show()

# 3. Main application execution
if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())
