from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QLabel, QTextEdit, QPushButton, QListWidget
)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ShortsFactory v0.1.0")
        self.resize(1000, 700)

        self.build()

    def build(self):
        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)

        title = QLabel("ShortsFactory")
        layout.addWidget(title)

        self.urls = QTextEdit()
        self.urls.setPlaceholderText("Paste video URLs here...")
        layout.addWidget(self.urls)

        self.button = QPushButton("Start Processing")
        layout.addWidget(self.button)

        layout.addWidget(QLabel("Queue"))

        self.queue = QListWidget()
        layout.addWidget(self.queue)

        layout.addWidget(QLabel("Logs"))

        self.logs = QTextEdit()
        self.logs.setReadOnly(True)
        self.logs.append("ShortsFactory initialized.")
        layout.addWidget(self.logs)
