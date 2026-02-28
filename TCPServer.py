from socket import *

# Server configuration
# Define the port number where the server will listen for incoming connections
serverPort = 12000

# Create a TCP/IP socket
# AF_INET: IPv4 address family
# SOCK_STREAM: TCP socket (reliable, connection-oriented)
serverSocket = socket(AF_INET, SOCK_STREAM)

# Bind the socket to the port
# '': Bind to all available network interfaces (0.0.0.0)
# This allows the server to accept connections from any network interface
serverSocket.bind(('', serverPort))

# Enable the server to accept incoming connections
# 1: Maximum number of queued connections (wait for up to 1 client)
serverSocket.listen(1)

print('The server is ready to receive')

# Main server loop - continuously accept and process client connections
while True:
    # Accept an incoming connection
    # Returns: tuple (socket for the connection, address of the client)
    # This call blocks until a client connects
    connectionSocket, addr = serverSocket.accept()
    
    # Receive message from the connected client
    # 1024: Maximum number of bytes to receive at once
    # decode(): Convert bytes to string using UTF-8 encoding
    message = connectionSocket.recv(1024).decode()
    
    # Convert the received message to uppercase
    capitalizedMessage = message.upper()
    
    # Send the modified message back to the client
    # encode(): Convert string to bytes using UTF-8 encoding
    connectionSocket.send(capitalizedMessage.encode())
    
    # Close the socket connection with this client
    # Note: The server socket (serverSocket) remains open to accept the next client
    connectionSocket.close()
    