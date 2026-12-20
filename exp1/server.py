import socket

# Create server socket
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

# Define IP and port
host = "127.0.0.1"
port = 12345

# Bind socket
server.bind((host, port))

# Listen for client
server.listen(5) #tells your server to start listening for incoming connections and allows up to 5 waiting clients in the queue before it starts rejecting or dropping new ones.

print("Server is waiting for client...")

# Accept connection
conn, addr = server.accept()

print("Connected with:", addr)

# Receive message
data = conn.recv(1024).decode() # reads up to 1,024 bytes (1 KB) of incoming data from the socket

print("Client:", data)

# Send response
conn.send("Hello Client!".encode())

# Close connection
conn.close()
server.close()