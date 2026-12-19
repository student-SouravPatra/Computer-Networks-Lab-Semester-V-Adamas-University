import socket

HOST = "127.0.0.1"
PORT = 5000

# step a: create a tcp socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# step b: bind to localhost and a port
server.bind((HOST, PORT))

# step c: listen for incoming connections
server.listen(1)
print("Server is listening on", HOST, PORT)

# step d: accept a client connection
conn, addr = server.accept()
print("Connection accepted from", addr)

# step e and f: receive the message and display it
message = conn.recv(1024).decode()
print("Message from client:", message)

# step g: send an acknowledgement to the client
ack = "Acknowledgement: your message '" + message + "' was received"
conn.sendall(ack.encode())

# step h: close the connection
conn.close()
server.close()
print("Connection closed")
