from PySide6.QtCore import QThread, Signal
from app.services.downloader import Downloader

class DownloadWorker(QThread):
    message = Signal(str)

    def __init__(self, urls):
        super().__init__()
        self.urls = urls

    def run(self):
        downloader = Downloader()

        for url in self.urls:
            try:
                self.message.emit(f"Downloading: {url}")
                downloader.download(url)
                self.message.emit("Finished")
            except Exception as e:
                self.message.emit(f"Error: {e}")
