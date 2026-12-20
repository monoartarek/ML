import socket

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

host = "127.0.0.1"
port = 12346

server.bind((host, port))

server.listen(5) # tells your server to start listening for incoming connections and allows up to 5 waiting clients in the queue before it starts rejecting or dropping new ones.

print("Echo server is running...")

conn, addr = server.accept()

print("Client connected:", addr)

while True:

    data = conn.recv(1024) # reads up to 1,024 bytes (1 KB) of incoming data from the socket

    if not data:
        break

    message = data.decode()

    print("Received:", message)

    # Echo the same message
    conn.sendall(data)

conn.close()
server.close()