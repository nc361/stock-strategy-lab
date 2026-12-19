import os
import sys
import time
import threading
import webbrowser
import uvicorn

# Point working directory to PyInstaller's temporary bundle folder when packaged
if getattr(sys, "frozen", False):
    os.chdir(sys._MEIPASS)

from app import app  # noqa: E402

def open_browser():
    time.sleep(1.5)
    webbrowser.open("http://127.0.0.1:8000")

if __name__ == "__main__":
    threading.Thread(target=open_browser, daemon=True).start()
    uvicorn.run(app, host="127.0.0.1", port=8000, log_level="warning")
