import http.server
import socketserver

PORT = 8000

class MyHandler(http.server.BaseHTTPRequestHandler):

    def do_GET(self):

        html = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>My First Web Server</title>
        </head>

        <body>
            <h1>Welcome to Python HTTP Server</h1>
            <p>This webpage is served using Python.</p>
        </body>
        </html>
        """

        self.send_response(200)

        self.send_header(
            "Content-type",
            "text/html"
        )

        self.end_headers()

        self.wfile.write(html.encode())


with socketserver.TCPServer(
    ("127.0.0.1", PORT),
    MyHandler
) as server:

    print("HTTP Server running on port", PORT)

    server.serve_forever()