# Experiment 03 – Basic Network Commands | ADAMAS UNIVERSITY

## Overview

This experiment covers command-line tools used to inspect host IP configuration, network reachability, ARP or neighbor mappings, listening ports, routing hops, DNS resolution, and host identification on Windows, Linux, and macOS.

The outputs in the original PDF are realistic **sample outputs**. They must be replaced with actual screenshots or locally captured, privacy-redacted output before personal submission.

## Problem Statement

Study and demonstrate basic TCP/IP network commands and interpret their output fields.

## Aim

To understand standard command-line utilities for diagnosing host, LAN, DNS, and Internet connectivity.

## Command Reference

| Command | Purpose | Windows | Linux | macOS |
|---|---|---|---|---|
| `ipconfig` | Basic adapter configuration | Yes | No | No |
| `ipconfig /all` | Detailed adapters, MAC, DHCP, DNS | Yes | No | No |
| `ip addr` | Address and interface configuration | No | Yes | Limited |
| `ifconfig` | Interface configuration on older systems | No | Legacy package/tooling | Yes, with platform changes |
| `ping` | ICMP or platform-specific echo connectivity | Yes | Yes | Yes |
| `arp -a` | ARP/neighbor cache | Yes | Often yes | Often yes |
| `ip neigh` | IPv4/IPv6 neighbor table | No | Yes | No |
| `netstat -an` | Connections and listening endpoints | Yes | Legacy | Yes, options vary |
| `ss -tuln` | TCP/UDP listening sockets | No | Yes | No |
| `tracert` | Trace route using ICMP/Windows implementation | Yes | No | No |
| `traceroute` | Trace route on Unix-like systems | No | Yes | Yes |
| `nslookup` | DNS lookup | Yes | Yes, package-dependent | Yes |
| `hostname` | Local host name | Yes | Yes | Yes |

### `ipconfig`

**Purpose:** Displays adapter IPv4/IPv6 configuration, subnet masks, and gateways.

**Syntax:** `ipconfig`

**Interpretation:** Adapter name, IPv4 address, prefix/subnet, link-local IPv6, lease status, and default gateway describe how the host participates on each network.

**Troubleshooting:** If no valid IPv4 address or only an APIPA address appears, check link state, DHCP service, or adapter settings.

### `ipconfig /all`

**Purpose:** Displays physical MAC address, DHCP state, DNS servers, lease details, and detailed adapter information.

**Syntax:** `ipconfig /all`

**Interpretation:** DHCP Enabled indicates automatic configuration; the MAC address identifies the local interface; DNS server addresses resolve names; the gateway handles off-link traffic.

### `ip addr`

**Purpose:** Displays Linux interface addresses and link state.

**Syntax:** `ip addr`

**Options:** `ip link`, `ip -br addr`, `ip route`.

**Interpretation:** Interface names, state flags, IPv4/IPv6 addresses, prefixes, and link scope identify each interface.

### `ifconfig`

**Purpose:** Legacy interface configuration utility.

**Syntax:** `ifconfig`

**Availability:** Historical on Linux and macOS; modern Linux distributions may require the `net-tools` package.

### `ping`

**Purpose:** Tests reachability and measures round-trip time using echo traffic.

**Syntax:** `ping 127.0.0.1`, `ping www.google.com`

**Interpretation:** Time is round-trip latency, TTL is hop/time constraint, and loss is the percentage of unanswered probes. ICMP replies may be blocked by firewalls.

**Windows example:** `ping -n 4 www.google.com`

**Linux/macOS example:** `ping -c 4 www.google.com`

### `arp -a`

**Purpose:** Maps local IPv4 addresses to MAC addresses.

**Syntax:** `arp -a`

**Interpretation:** Dynamic entries were learned through ARP and expire; static entries are manually configured or system-reserved. Do not publish real MAC addresses.

### `ip neigh`

**Purpose:** Displays Linux IPv4/IPv6 neighbor-table mappings.

**Syntax:** `ip neigh`

**States:** REACHABLE, STALE, DELAY, and FAILED indicate neighbor-cache state.

### `netstat -an`

**Purpose:** Displays active connections and listening ports.

**Syntax:** `netstat -an`

**Interpretation:** Proto, local address, foreign address, and state identify endpoints and TCP lifecycle. UDP has no TCP state.

### `ss -tuln`

**Purpose:** Displays listening TCP and UDP sockets on Linux.

**Syntax:** `ss -tuln`

**Options:** `-t` TCP, `-u` UDP, `-l` listening, `-n` numeric output.

**Interpretation:** Local address and port show exposed listeners. `ESTAB` or process details require additional flags.

### `tracert` and `traceroute`

**Purpose:** Display the hop path to a destination and response times.

**Windows:** `tracert www.google.com`

**Linux/macOS:** `traceroute www.google.com`

**Interpretation:** A list of router addresses or `*` entries represents responses or probes. Firewalls may suppress ICMP or UDP responses.

### `nslookup`

**Purpose:** Queries DNS records and resolvers.

**Syntax:** `nslookup www.google.com`

**Interpretation:** A non-authoritative response may come from a resolver cache. IPv4 and IPv6 answers are separate address families.

### `hostname`

**Purpose:** Prints the local host name.

**Syntax:** `hostname`

**Interpretation:** The hostname is a local identity label, not a security credential or unique hardware identifier.

## Relevant Networking Concepts

- IPv4 addresses identify interfaces; subnet masks determine the local network.
- Default gateways forward traffic outside the local subnet.
- DHCP assigns addresses and network parameters.
- DNS converts names to IP addresses.
- MAC addresses identify Ethernet interfaces on the local link.
- ARP or neighbor discovery associates IP addresses with MAC/link-layer addresses.
- ICMP carries echo and network error messages.
- TTL limits packet lifetime in terms of forwarding hops.
- TCP states include LISTEN, SYN-SENT, ESTABLISHED, and CLOSE-WAIT.
- Ports identify transport-layer applications.
- Packet loss and latency indicate reachability and delay, but neither proves every network path is healthy.

## Original Sample Outputs

The assignment includes realistic sample values. These values are examples and must not be represented as a real capture from this repository's environment.

## Privacy Rules

Before publication, remove or replace:

- Real MAC addresses
- Real hostnames
- Public IP addresses
- Private network topology
- Usernames
- Credentials or access tokens

## Common Errors

- Running a Windows command in Linux or macOS Terminal.
- Interpreting firewall-blocked ping as a failed DNS lookup.
- Confusing TTL with elapsed time.
- Assuming `LISTENING` means Internet exposure; binding address and firewall policy also matter.
- Publishing raw network configuration without redaction.

## Conclusion

The commands form a practical network diagnosis workflow: inspect configuration, test connectivity, resolve names, inspect neighbor mappings, review paths, and examine active connections or listeners.

## Original Assignment PDF

[Experiment-03-Network-Commands.pdf](./Experiment-03-Network-Commands.pdf)

## References

- [Microsoft `ipconfig` documentation](https://learn.microsoft.com/windows-server/administration/windows-commands/ipconfig)
- [Microsoft `ping` documentation](https://learn.microsoft.com/windows-server/administration/windows-commands/ping)
- [Linux iproute2 `ip` documentation](https://man7.org/linux/man-pages/man8/ip.8.html)
- [Linux `ss` documentation](https://man7.org/linux/man-pages/man8/ss.8.html)
- [RFC 826 — Address Resolution Protocol](https://www.rfc-editor.org/rfc/rfc826)

[Back to the main README](../../README.md)
