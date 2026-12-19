# TCP vs UDP | ADAMAS UNIVERSITY

## Connection Establishment

**TCP** establishes a connection using a three-way handshake: SYN, SYN-ACK, and ACK. It maintains sequence numbers and connection state.

**UDP** has no transport handshake. The application sends a datagram to a destination address and port.

## Reliability

TCP detects lost or damaged bytes and retransmits data. UDP does not retransmit lost datagrams and does not confirm delivery.

## Ordering

TCP provides an ordered byte stream to the receiver. UDP datagrams may arrive out of order or may not arrive at all.

## Error Handling

TCP uses sequence/acknowledgment information and retransmission timers. UDP depends on application-level checksums and optional application-level acknowledgements or sequence numbers.

## Retransmission

TCP retransmits missing or unacknowledged data. UDP provides no transport retransmission.

## Header Overhead

TCP has a 20-byte minimum header, with options that increase the size. UDP has an 8-byte header.

## Flow Control

TCP uses receiver window-based flow control. UDP does not provide transport flow control.

## Congestion Control

TCP includes congestion-control algorithms that respond to packet loss and network conditions. UDP does not provide a standard congestion-control mechanism for applications.

## Communication Behavior

TCP is stream-oriented and can coalesce or split application data across segments. UDP is datagram-oriented; send one datagram with `sendto()` and receive it with `recvfrom()`.

TCP message boundaries must be defined with framing or delimiters. UDP datagram boundaries are preserved by the datagram service, subject to delivery and size limits.

## Performance Considerations

TCP is suited to applications that need reliable ordered delivery and can accept connection setup and retransmission overhead. UDP is suited to low-overhead, real-time, or loss-tolerant communication where the application accepts or manages missing packets.

## Applications

| TCP examples | UDP examples |
|---|---|
| HTTP/HTTPS | DNS |
| SSH | DHCP |
| SMTP | SNMP |
| FTP | VoIP |
| Database sessions | Streaming |
| Reliable file transfer | Online-game state |

## Comprehensive Comparison

| Basis | TCP | UDP |
|---|---|---|
| Transport class | Connection-oriented | Connectionless |
| Delivery guarantee | Reliable | Best effort |
| Ordering | Ordered | Not guaranteed |
| Retransmission | Yes | No |
| Byte/datagram | Byte stream | Datagram |
| Header | 20 bytes minimum | 8 bytes |
| Flow control | Yes | No |
| Congestion control | Yes | No standard application-independent behavior |
| Latency | Can increase due to retransmission | Lower protocol overhead |
| Suitable for | Critical reliable transfer | Real-time/loss-tolerant transfer |
