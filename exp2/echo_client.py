import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

host = "127.0.0.1"
port = 12346

client.connect((host, port))

while True:

    message = input("Enter message: ")

    if message.lower() == "exit":
        break

    client.sendall(message.encode())

    response = client.recv(1024).decode()

    print("Echo from server:", response)

client.close()