import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

host = "127.0.0.1"
port = 12347

client.connect((host, port))

print("Connected to server")

while True:

    message = input("Enter message: ")

    if message.lower() == "exit":
        break

    client.sendall(message.encode())

    response = client.recv(1024).decode()

    print(response)

client.close()