"""
Start a local server and open the Price History dashboard in your browser.
Requires: Python 3 (no extra packages needed)
Usage:    python run.py
"""

import http.server
import os
import sys
import threading
import webbrowser

PORT = 8080
HOST = "127.0.0.1"
URL = f"http://{HOST}:{PORT}/visualize.html"


def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))

    handler = http.server.SimpleHTTPRequestHandler
    try:
        server = http.server.HTTPServer((HOST, PORT), handler)
    except OSError:
        print(f"Port {PORT} is already in use.")
        print(f"Try opening {URL} in your browser, or close the other process first.")
        sys.exit(1)

    threading.Timer(0.5, lambda: webbrowser.open(URL)).start()

    print(f"Serving at {URL}")
    print("Press Ctrl+C to stop.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
        server.server_close()


if __name__ == "__main__":
    main()
