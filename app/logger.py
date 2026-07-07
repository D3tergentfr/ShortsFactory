from datetime import datetime

def log(message):
    return f"[{datetime.now().strftime('%H:%M:%S')}] {message}"
