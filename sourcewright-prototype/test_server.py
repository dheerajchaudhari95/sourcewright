import http.server
import socketserver
import threading
import urllib.request
import time
import os

PORT = 8085
DIRECTORY = r"D:\DPM\sourcewright-prototype"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)
    def log_message(self, format, *args):
        pass # suppress console logging

server = socketserver.TCPServer(("", PORT), Handler)
thread = threading.Thread(target=server.serve_forever)
thread.daemon = True
thread.start()
print(f"Server started on port {PORT}")

pages = [
    "index.html", "services.html", "sourcing-blueprint.html", "how-we-work.html",
    "sample-blueprint.html", "sample-blueprint-delivery.html", "independence.html",
    "contact.html", "who-we-serve.html", "stage-delivery-installation.html",
    "insights.html", "insight-article.html", "about.html", "quick-fit-check.html",
    "diagnostic-intake.html", "booking-confirmation.html", "privacy.html"
]

all_ok = True
for page in pages:
    url = f"http://127.0.0.1:{PORT}/{page}"
    try:
        req = urllib.request.urlopen(url)
        status = req.getcode()
        size = len(req.read())
        print(f"GET {page} -> Status: {status}, Size: {size} bytes")
        if status != 200:
            all_ok = False
    except Exception as e:
        print(f"FAILED {page}: {e}")
        all_ok = False

server.shutdown()
server.server_close()
print(f"All 17 pages served successfully: {all_ok}")
