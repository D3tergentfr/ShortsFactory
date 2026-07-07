from pathlib import Path
import yt_dlp

class Downloader:
    def __init__(self, output="downloads"):
        self.output = output
        Path(output).mkdir(exist_ok=True)

    def download(self, url):
        options = {
            "outtmpl": f"{self.output}/%(title)s.%(ext)s",
            "format": "best"
        }

        with yt_dlp.YoutubeDL(options) as ydl:
            ydl.download([url])
