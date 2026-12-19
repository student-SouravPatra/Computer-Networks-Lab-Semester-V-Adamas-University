# Network Commands Reference | ADAMAS UNIVERSITY

This reference distinguishes Windows commands from Linux and macOS equivalents. Exact availability varies by operating system and package installation.

## Windows

| Command | Syntax | Purpose | Important Fields |
|---|---|---|---|
| IP configuration | `ipconfig` | List basic adapter information | IPv4, subnet, gateway |
| Detailed configuration | `ipconfig /all` | List DHCP, DNS, MAC, lease and adapter details | Physical Address, DHCP Server, DNS Servers |
| Interface test | `ping -n 4 127.0.0.1` | Test the local TCP/IP stack | Reply, bytes, time, TTL |
| ARP table | `arp -a` | Map IPv4 addresses to MAC addresses | Internet/Physical Address, type |
| Connections | `netstat -an` | List endpoints and TCP states | Proto, Local/Foreign Address, State |
| Route trace | `tracert host` | Trace routers to a host | Hop number, round-trip times, address |
| DNS lookup | `nslookup host` | Query DNS | Server, address, authoritative/non-authoritative |
| Host name | `hostname` | Print host name | Host name |

## Linux

| Command | Syntax | Purpose | Important Fields |
|---|---|---|---|
| Addresses | `ip addr` or `ip -br addr` | Interface addresses and state | Interface, state, address/prefix |
| Link state | `ip link` | Interface link status | UP/DOWN, MAC, MTU |
| Routes | `ip route` | Routing table | Destination, gateway, interface |
| Ping | `ping -c 4 host` | Reachability and latency | RTT, loss, TTL |
| Neighbor table | `ip neigh` | IPv4/IPv6 neighbor mapping | IP, MAC, state |
| Listening sockets | `ss -tuln` | TCP/UDP listeners | Local address, port, protocol |
| Route trace | `traceroute host` | Router path | Hop, response times |
| DNS lookup | `nslookup host` or `dig host` | DNS response | Resolver, record, answer |
| Host name | `hostname` | Print host name | Host name |
| Legacy interface | `ifconfig` | Legacy interface view if installed | inet, netmask, broadcast, ether |

## macOS

| Command | Syntax | Purpose | Important Fields |
|---|---|---|---|
| Addresses | `ifconfig` | Interface address details | inet, netmask, ether |
| Ping | `ping -c 4 host` | Reachability and latency | RTT, loss |
| ARP table | `arp -a` | IPv4 neighbor mapping | IP, MAC, interface |
| Connections | `netstat -an` | Active endpoints/listeners | Proto, addresses, state |
| Route trace | `traceroute host` | Router path | Hop, response times |
| DNS lookup | `nslookup host` | DNS lookup | Server, answer |
| Host name | `hostname` | Print host name | Host name |

## Core Interpretations

### Address Configuration

- `255.255.255.0` corresponds to `/24`.
- Default gateway handles off-link destinations.
- A `169.254.x.x` address normally indicates no usable DHCP lease or link-local configuration.
- A DHCP server assigns address and network parameters dynamically.

### DNS

- The resolver is the DNS server consulted by the client.
- An A record is an IPv4 answer; AAAA is IPv6.
- Authoritative answers come directly from authoritative DNS servers; cached answers may be non-authoritative.

### ARP and Neighbor State

- `dynamic` means learned and cache-managed.
- `static` means fixed.
- A broadcast address or multicast entry is not a host-to-host unicast mapping.

### TCP States

| State | Meaning |
|---|---|
| LISTEN | Server waits for connection requests |
| SYN-SENT | Client sent a SYN |
| ESTABLISHED | Connection is active |
| TIME-WAIT | Local endpoint waits after close |
| CLOSE-WAIT | Remote endpoint closed; local application must finish closing |

### Routing Hops

- TTL limits forwarding lifetime.
- `*` in a route trace means no response was received for a probe.
- A blocked ICMP probe may explain missing replies even when application traffic succeeds.

## Privacy

Redact real MAC addresses, private hostnames, internal IP topology, and public IP addresses before posting command output. Use loopback and RFC 5737 documentation addresses in public examples when possible.
