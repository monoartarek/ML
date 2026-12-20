from http.server import HTTPServer, SimpleHTTPRequestHandler


class ReusableHTTPServer(HTTPServer):
    allow_reuse_address = True


HOST = "127.0.0.2"
PORT = 8080

if __name__ == "__main__":
    server = ReusableHTTPServer((HOST, PORT), SimpleHTTPRequestHandler)
    print("Website running for shimanta.com")
    print(f"Open: http://{HOST}:{PORT} (or http://127.0.0.2:{PORT})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nHTTP Server stopped.")
    finally:
        server.server_close()