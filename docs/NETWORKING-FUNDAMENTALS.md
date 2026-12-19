# Networking Fundamentals | ADAMAS UNIVERSITY

## OSI Model

| Layer | Name | Typical responsibility | Examples |
|---|---|---|---|
| 7 | Application | User/application protocols | HTTP, DNS, SMTP |
| 6 | Presentation | Encoding, encryption, compression | TLS, MIME |
| 5 | Session | Session coordination | RPC/session protocols |
| 4 | Transport | End-to-end delivery | TCP, UDP |
| 3 | Network | Logical addressing and routing | IPv4, IPv6, ICMP |
| 2 | Data Link | Local frame delivery | Ethernet, switches, MAC |
| 1 | Physical | Bits and transmission media | Copper, fiber, radio |

## TCP/IP Model

The common TCP/IP view combines application-facing, transport, internet, and network-access responsibilities. It is a practical implementation model and can be mapped to the OSI model.

| TCP/IP layer | OSI mapping | Responsibilities |
|---|---|---|
| Application | 5–7 | DNS, HTTP, DHCP, SMTP |
| Transport | 4 | TCP/UDP endpoints and ports |
| Internet | 3 | IP addressing and routing |
| Link/Network Access | 1–2 | Ethernet framing and physical transmission |

## IPv4 Addressing

An IPv4 address is a 32-bit interface identifier. A subnet mask or prefix length separates network and host portions.

Example:

```text
192.168.1.10/24
Network: 192.168.1.0
Broadcast: 192.168.1.255
Usable unicast hosts: 192.168.1.1–192.168.1.254
```

Private address ranges include `10.0.0.0/8`, `172.16.0.0/12`, and `192.168.0.0/16`.

A `/30` prefix supplies two usable host addresses, commonly used for point-to-point router links:

```text
10.0.0.0/30
Network 10.0.0.0
Usable routers 10.0.0.1 and 10.0.0.2
Broadcast 10.0.0.3
```

## IPv6

IPv6 uses 128-bit addresses and hexadecimal colon notation. It supports link-local addresses, global unicast addresses, multicast, and neighbor discovery. A `/64` LAN prefix is the common interface/subnet allocation model.

## MAC Addresses

A 48-bit MAC address identifies a local Ethernet or Wi-Fi interface. Ethernet switches learn source MAC addresses and associate them with ingress ports. ARP (IPv4) and Neighbor Discovery (IPv6) map network addresses to link addresses.

## Network Devices

- **Hub:** Layer 1 repeater; repeats all signals.
- **Switch:** Layer 2 local forwarding device; learns MAC addresses and separates collision domains per port.
- **Router:** Layer 3 forwarding device; exchanges routes and connects IP networks.
- **Access point:** Wi-Fi link and switching/forwarding function.
- **Firewall:** Filters traffic based on policy.

## Topologies

- **Bus:** Shared medium; historically limited by collisions and cable failure.
- **Star:** End devices connect to a central switch; common in Ethernet LANs.
- **Mesh:** Multiple paths improve redundancy.
- **Ring:** Devices form a circular path; used in specific technologies.
- **Hybrid:** Combines two or more topology types.

## Transmission Media

UTP and STP carry electrical Ethernet signals. Coaxial cable provides controlled impedance and shielding. Fiber carries light and is suited to high-bandwidth and long-distance links. Wireless networks use radio or infrared signals.

## Routing

Routers select forwarding paths using directly connected, static, or dynamic routes.

- **Distance vector:** exchanges distances and next hops; RIP uses hop count.
- **Link state:** builds a topology view; OSPF and IS-IS use link-state databases.
- **Static routing:** manually configured and predictable.
- **Default route:** `0.0.0.0/0` or `::/0` for unknown destinations.

RIP has an administrative distance of 120 and marks 16 hops as unreachable.

## Transport Protocols

TCP provides reliable ordered byte-stream communication. UDP provides low-overlap datagram delivery without transport-level delivery guarantees. Port numbers identify application endpoints above the IP address.
