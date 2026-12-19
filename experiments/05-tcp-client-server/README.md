# Experiment 05 – TCP Client-Server Communication | ADAMAS UNIVERSITY

## Overview

This experiment implements a loopback TCP client-server application using Python's `socket` module.

## Problem Statement

Create a TCP server that listens on `127.0.0.1:5000`, accepts one client, receives a message, and sends an acknowledgement. Create a client that connects, sends a user-entered message, and displays the acknowledgement.

## Aim

To demonstrate connection-oriented communication using TCP sockets.

## Objectives

- Understand TCP sockets and the three-way handshake.
- Bind and listen on an IPv4 loopback address.
- Accept a connection and exchange application data.
- Encode and decode text.
- Close client and server connections correctly.

## Prerequisites

- Python 3
- Two terminal windows
- Port 5000 available locally

## Tools and Technologies

- Python standard `socket` module
- Visual Studio Code
- Windows PowerShell or Command Prompt

## Theoretical Background

TCP is a connection-oriented, reliable byte-stream transport. Before application data flows, the client and server complete a three-way handshake: SYN, SYN-ACK, and ACK. TCP provides ordering, retransmission, and acknowledgement of bytes, while flow control and congestion control protect the receiver and network.

`127.0.0.1` is the IPv4 loopback address. Data sent there remains inside the local host and does not require an external network. Port 5000 identifies this application endpoint.

TCP does not preserve application message boundaries. The simplified educational server calls `recv(1024)` once. A production implementation would loop until a complete application frame or EOF is received and define a framing protocol.

## Algorithms

### Server

1. Create an IPv4 TCP socket.
2. Set the address-reuse socket option.
3. Bind to `127.0.0.1:5000`.
4. Listen for one connection.
5. Accept a connection.
6. Receive up to 1024 bytes.
7. Decode and display the message.
8. Send an acknowledgement.
9. Close the connection and listening socket.

### Client

1. Create an IPv4 TCP socket.
2. Connect to `127.0.0.1:5000`.
3. Read a message from the user.
4. Encode and send all bytes.
5. Receive an acknowledgement.
6. Display the response.
7. Close the socket.

## Communication Flow

```mermaid
sequenceDiagram
    participant C as TCP Client
    participant S as TCP Server
    C->>S: TCP SYN
    S-->>C: SYN + ACK
    C->>S: ACK
    C->>S: sendall("Hello Server")
    S-->>C: sendall(Acknowledgement)
    C->>C: close()
    S->>S: close()
```

## Source Code

- [server.py](./server.py)
- [client.py](./client.py)

### Key Socket Calls

| Call | Purpose |
|---|---|
| `socket.socket(socket.AF_INET, socket.SOCK_STREAM)` | Create an IPv4 TCP socket |
| `setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)` | Allow address reuse under supported conditions |
| `bind((HOST, PORT))` | Assign local address and port |
| `listen(1)` | Enter listening state with a backlog |
| `accept()` | Accept a connection and return a client socket/address |
| `connect((HOST, PORT))` | Establish the TCP connection |
| `recv(1024)` | Receive up to 1024 available bytes |
| `sendall(data)` | Send all application bytes or raise an error |
| `encode()` / `decode()` | Convert text to bytes and bytes to text |
| `close()` | Release the socket |

### Server Line-by-Line Explanation

- `HOST` and `PORT` define the loopback endpoint.
- `socket.AF_INET` selects IPv4.
- `SOCK_STREAM` selects TCP.
- `SO_REUSEADDR` can reduce address reuse errors after restarts.
- `bind()` associates the socket with the local endpoint.
- `listen(1)` enables waiting for an incoming connection.
- `accept()` blocks until a client connects.
- `recv(1024)` reads available data; it does not guarantee exactly one application message.
- `sendall()` sends the acknowledgment reliably as bytes.
- `close()` releases both sockets.

### Client Line-by-Line Explanation

- `connect()` performs the TCP connection handshake.
- `input()` obtains text from the user.
- `sendall(message.encode())` transmits UTF-8/locale-compatible bytes in this implementation's default encoding.
- `recv(1024)` receives the acknowledgement.
- `decode()` converts bytes to text.

## Execution Procedure

Terminal 1:

```powershell
cd .\experiments\05-tcp-client-server
python server.py
```

Terminal 2:

```powershell
cd .\experiments\05-tcp-client-server
python client.py
```

Enter `Hello Server` at the client prompt.

## Expected Output

Server:

```text
Server is listening on 127.0.0.1 5000
Connection accepted from ('127.0.0.1', <ephemeral-port>)
Message from client: Hello Server
Connection closed
```

Client:

```text
Connected to server 127.0.0.1 5000
Enter a message: Hello Server
Server response: Acknowledgement: your message 'Hello Server' was received
Connection closed
```

The client port is ephemeral and may change.

## Actual Test Status

Actual localhost testing results are recorded in `outputs/` after syntax, import, exchange, acknowledgement, and process cleanup validation. The repository does not claim live testing beyond the captured command output.

## Advantages

- Reliable byte-stream delivery
- Ordering and retransmission
- Flow control and congestion control
- Well-defined connection lifecycle

## Limitations

- Higher overhead and latency than UDP
- No application-level message boundary in the simple implementation
- One client is handled by the original server
- Text encoding is not explicitly negotiated

## Practical Applications

Web traffic, file transfer, remote login, email, database clients, APIs, and other applications requiring reliable ordered delivery.

## Troubleshooting

- `Address already in use`: wait for the previous port owner to exit or verify another process is not using port 5000.
- `Connection refused`: start the server before the client.
- Empty or partial receive: implement application framing or a receive loop.
- Unicode loss: use an explicit encoding such as UTF-8 and consistent send/receive length handling.

## Conclusion

The original implementation demonstrates TCP connection setup, data exchange, acknowledgement, and connection termination on localhost.

## Original Assignment PDF

[Experiment-05-TCP-Client-Server.pdf](./Experiment-05-TCP-Client-Server.pdf)

## References

- [Python `socket` module](https://docs.python.org/3/library/socket.html)
- [RFC 793 — TCP](https://www.rfc-editor.org/rfc/rfc793)
- [RFC 793 section on sequence and acknowledgment](https://www.rfc-editor.org/rfc/rfc793)

[Back to the main README](../../README.md)
