import socket

HOST = "127.0.0.1"
PORT = 5000

# step a: create a tcp socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# step b: connect to the server
client.connect((HOST, PORT))
print("Connected to server", HOST, PORT)

# step c: accept a message from the user
message = input("Enter a message: ")

# step d: send the message to the server
client.sendall(message.encode())

# step e and f: receive the acknowledgement and display it
response = client.recv(1024).decode()
print("Server response:", response)

# step g: close the connection
client.close()
print("Connection closed")
