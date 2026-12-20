import http.server
import socketserver

PORT = 8000

Handler = http.server.SimpleHTTPRequestHandler

with socketserver.TCPServer(
    ("127.0.0.1", PORT),
    Handler
) as server:

    print("Localhost HTTP Server Started")

    print("Open: http://127.0.0.1:8000")

    server.serve_forever()