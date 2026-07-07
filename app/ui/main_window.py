from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout,
    QLabel, QTextEdit, QPushButton, QListWidget
)
from app.workers.download_worker import DownloadWorker

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("ShortsFactory v0.2.0")
        self.resize(1000, 700)
        self.worker = None
        self.build()

    def build(self):
        root = QWidget()
        self.setCentralWidget(root)

        layout = QVBoxLayout(root)

        layout.addWidget(QLabel("ShortsFactory Downloader"))

        self.urls = QTextEdit()
        self.urls.setPlaceholderText("Paste YouTube URLs here, one per line...")
        layout.addWidget(self.urls)

        self.button = QPushButton("Download")
        self.button.clicked.connect(self.start_download)
        layout.addWidget(self.button)

        layout.addWidget(QLabel("Queue"))
        self.queue = QListWidget()
        layout.addWidget(self.queue)

        layout.addWidget(QLabel("Logs"))
        self.logs = QTextEdit()
        self.logs.setReadOnly(True)
        layout.addWidget(self.logs)

    def start_download(self):
        urls = [
            x.strip()
            for x in self.urls.toPlainText().splitlines()
            if x.strip()
        ]

        self.worker = DownloadWorker(urls)
        self.worker.message.connect(self.logs.append)
        self.worker.start()
