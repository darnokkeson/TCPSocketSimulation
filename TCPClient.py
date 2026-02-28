from socket import *

# Server configuration
# serverIP: IP address of the server machine
#   - Use '127.0.0.1' or 'localhost' if server is on the same machine
#   - Use the server's actual IP (e.g., '192.168.1.10') if on different machine in same network
serverIP = '127.0.0.1'

# serverPort: TCP port number that the server is listening on
serverPort = 12000

# Create a TCP/IP socket
# AF_INET: IPv4 address family
# SOCK_STREAM: TCP socket (reliable, connection-oriented)
clientSocket = socket(AF_INET, SOCK_STREAM)

# Establish connection to the server via TCP 3-way handshake
# Step 1: Client sends SYN packet to server
# Step 2: Server responds with SYN-ACK packet
# Step 3: Client sends ACK packet back to server
# After these 3 steps, the connection is established and ready for data transmission
clientSocket.connect((serverIP, serverPort))

message = input('Input lowercase sentence: ')

# you dont have to indicate the server address because 
# this is done by clientSocket.connect()
clientSocket.send(message.encode())

# Receive the response from the server
# 1024: Maximum number of bytes to receive at once
modifiedMessage = clientSocket.recv(1024)

# Display the response from the server
# decode(): Convert bytes back to string using UTF-8 encoding
print('message from server: ', modifiedMessage.decode())

# Close the socket connection to free resources
clientSocket.close()
