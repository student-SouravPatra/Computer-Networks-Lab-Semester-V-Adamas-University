import socket

HOST = "127.0.0.1"
PORT = 12345

# create a UDP socket (SOCK_DGRAM = UDP)
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))
print(f"UDP echo server listening on {HOST}:{PORT}")

while True:
    data, addr = server.recvfrom(1024)
    message = data.decode()
    print(f"Received from {addr}: {message}")
    if message.lower() == "exit":
        print("Exit received. Server shutting down.")
        break
    server.sendto(data, addr)

server.close()
