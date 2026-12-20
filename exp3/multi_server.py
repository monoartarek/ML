import socket
import threading # Python provides the threading module for multithreading.

host = "127.0.0.1"
port = 12347

def handle_client(conn, addr):

    print("Connected:", addr)

    while True:

        data = conn.recv(1024)

        if not data:
            break

        message = data.decode()

        print("Client:", message)

        response = "Server received: " + message

        conn.sendall(response.encode())

    conn.close()

    print("Disconnected:", addr)


server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.bind((host, port))

server.listen(5)

print("Multithreaded server running...")

while True:

    conn, addr = server.accept()

    thread = threading.Thread(
        target=handle_client,
        args=(conn, addr)
    )

    thread.start()