import socket

HOST = "127.0.0.2"
PORT = 8053

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
try:
    domain = input("Enter domain name: ").strip()
    client.sendto(domain.encode(), (HOST, PORT))
    ip, _ = client.recvfrom(1024)
    print("Resolved IP:", ip.decode())
finally:
    client.close()