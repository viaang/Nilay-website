import http.server
import socketserver
import webbrowser
import threading
import time

# Choose a port (8000 is standard)
PORT = 8000

def open_browser():
    # Wait 1.5 seconds for the server to spin up
    time.sleep(1.5)
    print("Opening Nexus Spiral site...")
    webbrowser.open(f"http://localhost:{PORT}")

# Launch the browser in a separate background thread
threading.Thread(target=open_browser).start()

# Start the Python Web Server
handler = http.server.SimpleHTTPRequestHandler
with socketserver.TCPServer(("", PORT), handler) as httpd:
    print(f"Server started at http://localhost:{PORT}")
    print("Press Ctrl + C to stop")
    httpd.serve_forever()