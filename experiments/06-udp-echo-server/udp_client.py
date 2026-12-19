import socket

SERVER = ("127.0.0.1", 12345)

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

client.settimeout(3)

while True:
    msg = input("Enter message (type exit to quit): ")
    client.sendto(msg.encode(), SERVER)
    if msg.lower() == "exit":
        break
    try:
        reply, _ = client.recvfrom(1024)
        print("Echo from server:", reply.decode())
    except socket.timeout:
        print("No reply from server (timed out)")

client.close()
