# Experiment 6: UDP-Based Echo Server and Client Using Python Sockets

## Overview

This experiment implements an echo server and client over IPv4 UDP using Python's `socket` module.

## Problem Statement

Implement a UDP echo server and client that exchange datagrams on `127.0.0.1:12345`. The server returns exactly the received payload unless the message is `exit`.

## Aim

To demonstrate connectionless datagram communication using UDP sockets.

## Requirements

- Python 3
- Two terminal windows
- Port 12345 available locally
- Standard library `socket` module

## Theoretical Background

UDP is connectionless and message-oriented. A sender creates a datagram and assigns source/destination addresses and ports. UDP has an 8-byte header and does not provide acknowledgements, retransmission, ordering, or flow control.

`SOCK_DGRAM` selects UDP in Python. `recvfrom()` returns both data and the sender address. `sendto()` sends one datagram to a destination.

## Algorithms

### Server

1. Create an IPv4 UDP socket.
2. Bind to `127.0.0.1:12345`.
3. Receive a datagram.
4. Print the sender and payload.
5. If the payload is `exit`, close and stop.
6. Otherwise send the payload back to the sender.
7. Repeat.

### Client

1. Create an IPv4 UDP socket.
2. Set a 3-second receive timeout.
3. Read a message.
4. Send it to `127.0.0.1:12345`.
5. If `exit`, close and stop.
6. Otherwise receive and print the echo.
7. On timeout, print a timeout message.
8. Repeat.

## Communication Flow

```mermaid
sequenceDiagram
    participant C as UDP Client
    participant S as UDP Echo Server
    C->>S: sendto("Hello UDP")
    S-->>C: sendto(same bytes)
    C->>S: sendto("exit")
    Note over S: Server shuts down
```

## Source Code

- [udp_server.py](./udp_server.py)
- [udp_client.py](./udp_client.py)

## Socket Function Explanations

| Function | Purpose |
|---|---|
| `socket.socket(AF_INET, SOCK_DGRAM)` | Create an IPv4 UDP socket |
| `bind((HOST, PORT))` | Assign the server's local endpoint |
| `recvfrom(1024)` | Receive data and sender address |
| `sendto(data, addr)` | Send a datagram to one address |
| `settimeout(3)` | Stop an individual receive from waiting longer than 3 seconds |
| `encode()` / `decode()` | Convert text to bytes and back |
| `close()` | Release the socket |

The UDP server has no `listen()` or `accept()` calls because UDP is connectionless.

## Execution Procedure

Terminal 1:

```powershell
cd .\experiments\06-udp-echo-server
python udp_server.py
```

Terminal 2:

```powershell
cd .\experiments\06-udp-echo-server
python udp_client.py
```

Tests:

- Enter `Hello UDP`
- Enter a second message
- Enter `exit`
- To test timeout, stop or block the server, then send a message

## Expected Output

Server:

```text
UDP echo server listening on 127.0.0.1:12345
Received from ('127.0.0.1', <ephemeral-port>): Hello UDP
Received from ('127.0.0.1', <ephemeral-port>): Computer Networks Lab 6
Received from ('127.0.0.1', <ephemeral-port>): exit
Exit received. Server shutting down.
```

Client:

```text
Enter message (type exit to quit): Hello UDP
Echo from server: Hello UDP
Enter message (type exit to quit): Computer Networks Lab 6
Echo from server: Computer Networks Lab 6
Enter message (type exit to quit): exit
```

## Timeout Behavior

After a timeout, the UDP client prints:

```text
No reply from server (timed out)
```

A timeout means no datagram was received within 3 seconds. It does not prove the request or reply was never sent.

## TCP vs UDP

| Basis | TCP | UDP |
|---|---|---|
| Connection | Three-way handshake; connection-oriented | No handshake; connectionless |
| Reliability | Retransmission and acknowledgements | No acknowledgement or retransmission |
| Ordering | Ordered byte stream | Application receives datagrams; no delivery guarantee |
| Error handling | Transport-managed recovery | Optional application recovery |
| Header size | 20 bytes minimum | 8 bytes |
| Flow control | Yes | No transport flow control |
| Congestion control | Yes | Application/network-dependent |
| Communication | Stream-oriented | Datagram-oriented |
| Performance | More overhead | Lower overhead and per-packet simplicity |
| Applications | Web, email, file transfer | DNS, streaming, VoIP, game updates |

## Advantages

- Low protocol overhead
- No connection setup
- Simple request-reply implementation
- Suitable for loss-tolerant or latency-sensitive data

## Limitations

- Packet loss
- No delivery or ordering guarantee
- No retransmission
- No congestion control in the base protocol
- Application must define framing and recovery

## Practical Applications

DNS, DHCP, video/audio streaming, VoIP, online gaming, network discovery, and telemetry.

## Troubleshooting

- `Address already in use`: verify no server or unrelated process already owns port 12345.
- Timeout: check the server process and localhost binding.
- Echo missing: verify that the server did not receive `exit`.
- Garbled text: agree on an encoding such as UTF-8.
- Lost datagram: UDP may not deliver it; use a message ID and retransmission if application reliability is required.

## Result

The original implementation is expected to return the exact payload and stop when `exit` is received.

## Conclusion

UDP provides a fast, connectionless echo mechanism, but applications must handle loss and timeout behavior explicitly.

## Actual Test Status

Actual localhost testing results are recorded in `outputs/` after execution.

## Original Assignment PDF

[Experiment-06-UDP-Echo-Server.pdf](./Experiment-06-UDP-Echo-Server.pdf)

## References

- [Python `socket` module](https://docs.python.org/3/library/socket.html)
- [RFC 768 — UDP](https://www.rfc-editor.org/rfc/rfc768)
- [RFC 791 — Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)

[Back to the main README](../../README.md)
