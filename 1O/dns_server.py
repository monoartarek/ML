import socket

HOST = "127.0.0.2"
PORT = 8053

dns_records = {
    "shimanta": "127.0.0.2",
    "shimanta.com": "127.0.0.2",
}

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))

print("Local DNS Server running...")
print(f"Listening on {HOST}:{PORT}")

try:
    while True:
        data, addr = server.recvfrom(1024)
        domain = data.decode().strip().lower()
        print("DNS Query:", domain)
        ip = dns_records.get(domain, "Domain not found")
        server.sendto(ip.encode(), addr)
except KeyboardInterrupt:
    print("\nDNS Server stopped.")
finally:
    server.close()