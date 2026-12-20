import socket

# Create client socket
client = socket.socket(
    socket.AF_INET, #Tells the socket to use IPv4 addresses (standard addresses like 127.0.0.1).
    socket.SOCK_STREAM  # Tells the socket to use TCP,
    # which ensures data arrives reliably and in the exact order it was sent.
)

# Server address
host = "127.0.0.1" # Sets the target IP address to localhost—meaning the server is running on your own computer.
port = 12345 # Sets the specific port number (door) on that computer where the server program is listening.

# Connect to server
client.connect((host, port))

# Send message
client.send("Hello Server!".encode())

# Receive response
data = client.recv(1024).decode()

print("Server:", data)

# Close connection
client.close()