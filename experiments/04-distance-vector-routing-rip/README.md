# Experiment 04 – Distance Vector Routing Using RIP | ADAMAS UNIVERSITY

## Overview

This experiment designs a three-router, three-switch, and six-PC network and configures RIPv2. It preserves the original addressing scheme and router commands from the assignment.

## Problem Statement

Three departments operate separate LANs. Configure routing so hosts can communicate across all three LANs using RIP.

## Aim

To design a small internetwork and configure distance vector routing with the Routing Information Protocol.

## Requirements

- Three Router 2811 devices
- Three Switch 2960 devices
- Six PCs
- WIC-2T serial modules
- Two serial links

## Prerequisites

- IP addressing and `/24` and `/30` subnet masks
- Router interface configuration
- DCE/DTE serial concepts
- Basic Cisco IOS CLI

## Theoretical Background

### Distance Vector Routing

Each router learns destination distances and next hops from neighboring routers. The Bellman-Ford algorithm updates a route when a neighbor advertises a better destination cost.

### RIP

RIP is a distance vector protocol using hop count. RIPv2 is classless, supports subnet masks and VLSM, sends updates to `224.0.0.9`, uses UDP port 520, and has an administrative distance of 120. The maximum valid metric is 15; 16 is unreachable.

RIP drawbacks include slow convergence compared with link-state protocols, periodic updates, and hop-count limitations. Loop-prevention mechanisms include split horizon, route poisoning, and hold-down behavior. RIPv1 is classful; this assignment uses RIPv2 with `no auto-summary`.

## Original Network Topology

<p align="center">
  <img src="./diagrams/rip-network-topology.png" alt="Original RIP topology with three routers, switches, and six PCs" width="650">
</p>

*Original assignment topology.*

<p align="center">
  <img src="./diagrams/packet-tracer-logical-topology.png" alt="Packet Tracer-style logical topology for the RIP lab" width="650">
</p>

*Packet Tracer-style illustration. The original PDF explicitly labels it as a simulated example, not a live capture.*

## IP Addressing

| Network | Address | Mask |
|---|---|---|
| LAN 1 | 192.168.1.0 | 255.255.255.0 (/24) |
| LAN 2 | 192.168.2.0 | 255.255.255.0 (/24) |
| LAN 3 | 192.168.3.0 | 255.255.255.0 (/24) |
| R0-R1 serial | 10.0.0.0 | 255.255.255.252 (/30) |
| R1-R2 serial | 10.0.0.4 | 255.255.255.252 (/30) |

## Router Interfaces

| Router | Interface | IP Address | Mask |
|---|---|---|---|
| R0 | FastEthernet0/0 | 192.168.1.1 | 255.255.255.0 |
| R0 | Serial0/0/0 DCE | 10.0.0.1 | 255.255.255.252 |
| R1 | FastEthernet0/0 | 192.168.2.1 | 255.255.255.0 |
| R1 | Serial0/0/0 | 10.0.0.2 | 255.255.255.252 |
| R1 | Serial0/0/1 DCE | 10.0.0.5 | 255.255.255.252 |
| R2 | FastEthernet0/0 | 192.168.3.1 | 255.255.255.0 |
| R2 | Serial0/0/0 | 10.0.0.6 | 255.255.255.252 |

## PC Addressing

| PC | IP Address | Mask | Gateway | Switch |
|---|---|---|---|---|
| PC0 | 192.168.1.2 | 255.255.255.0 | 192.168.1.1 | Switch0 Fa0/2 |
| PC1 | 192.168.1.3 | 255.255.255.0 | 192.168.1.1 | Switch0 Fa0/3 |
| PC2 | 192.168.2.2 | 255.255.255.0 | 192.168.2.1 | Switch1 Fa0/2 |
| PC3 | 192.168.2.3 | 255.255.255.0 | 192.168.2.1 | Switch1 Fa0/3 |
| PC4 | 192.168.3.2 | 255.255.255.0 | 192.168.3.1 | Switch2 Fa0/2 |
| PC5 | 192.168.3.3 | 255.255.255.0 | 192.168.3.1 | Switch2 Fa0/3 |

## Device Connections

- Router Fa0/0 to its switch Fa0/1 using Copper Straight-Through.
- Each PC FastEthernet0 to switch Fa0/2 or Fa0/3 using Copper Straight-Through.
- R0 Serial0/0/0 to R1 Serial0/0/0 using Serial DCE; R0 is the DCE in this link.
- R1 Serial0/0/1 to R2 Serial0/0/0 using Serial DCE; R1 is the DCE in this link.

DCE provides or supplies the clocking signal. `clock rate 64000` is configured on R0 and R1 in this assignment because those interfaces are on the DCE ends.

## Step-by-Step Procedure

1. Place three 2811 routers, three 2960 switches, and six PCs.
2. Insert WIC-2T modules into routers as required.
3. Build the LAN and serial connections.
4. Configure all PC addresses, masks, and gateways.
5. Configure each router interface and serial clock rate.
6. Enable RIPv2 on every router.
7. Advertise LAN and serial networks with `network` commands.
8. Use `no auto-summary` for consistent classless behavior.
9. Save configurations and test connectivity.

## Complete Router Configurations

- [R0.txt](./configurations/R0.txt)
- [R1.txt](./configurations/R1.txt)
- [R2.txt](./configurations/R2.txt)

## Configuration Command Explanations

| Command | Purpose |
|---|---|
| `enable` | Enter privileged EXEC mode |
| `configure terminal` | Enter global configuration mode |
| `hostname R0` | Assign a router name |
| `interface fastEthernet 0/0` | Select the LAN interface |
| `interface serial 0/0/0` | Select a serial interface |
| `ip address ...` | Assign interface IP and subnet mask |
| `clock rate 64000` | Set serial clock on DCE |
| `no shutdown` | Administratively enable interface |
| `router rip` | Enter RIP configuration |
| `version 2` | Use RIPv2 |
| `network 192.168.1.0` | Enable RIP on matching interfaces/advertise network |
| `no auto-summary` | Prevent classful summarization |
| `exit` | Leave the current configuration mode |
| `end` | Return to privileged EXEC mode |
| `write memory` | Save startup configuration |

## Verification

The assignment specifies:

```text
R0#show ip route
R0#show ip protocols
R0#show ip interface brief
R0#debug ip rip
PC>ping 192.168.3.2
PC>tracert 192.168.3.2
```

`show ip route` classifies routes with codes:

- `C`: directly connected
- `R`: learned by RIP
- `[120/1]`: administrative distance/hop count

Expected R0 routes include direct `192.168.1.0/24`, direct `10.0.0.0/30`, RIP routes for `192.168.2.0/24`, `192.168.3.0/24`, and `10.0.0.4/30`.

## Original Output Illustrations

<p align="center">
  <img src="./diagrams/pc-ip-configuration.png" alt="Original sample PC IP configuration screen" width="650">
</p>

*Original PC IP configuration illustration. It is labeled by the assignment as a simulated example.*

<p align="center">
  <img src="./diagrams/lan-connectivity-output.png" alt="Original LAN ping verification output" width="650">
</p>

*Original LAN connectivity illustration.*

<p align="center">
  <img src="./diagrams/routing-table-output.png" alt="Original show ip route output illustration" width="650">
</p>

*Original routing-table illustration.*

<p align="center">
  <img src="./diagrams/inter-lan-ping-traceroute-output.png" alt="Original inter-LAN ping and tracert illustration" width="650">
</p>

*Original inter-LAN ping and tracert illustration.*

## Observations

- Same-LAN ping tests confirm switch and gateway reachability.
- Cross-LAN ping tests confirm RIP route exchange.
- R0 learns remote LANs through R1.
- R2 learns the R0 LAN through R1.

These are original assignment results/illustrations, not independently verified live Packet Tracer executions in this repository.

## Common Errors

- Serial interface status remains down if the DCE clock rate is missing.
- An incorrect subnet mask creates invalid or unreachable routes.
- Wrong gateway points a PC to the wrong default router.
- Enabling RIP on only one router prevents routing convergence.
- `no auto-summary` omission in RIPv1-style behavior can change route advertisement.
- A serial cable reversed or an interface shut down prevents neighbor formation.

## Result

The original assignment records successful connectivity within all three LANs and between LANs after RIP configuration.

## Conclusion

RIP dynamically distributes network reachability information and builds routes based on hop count. RIPv2 is suitable for this small three-router topology but has scale and convergence limitations.

## Original Assignment PDF

[Experiment-04-RIP-Routing.pdf](./Experiment-04-RIP-Routing.pdf)

## References

- [RFC 2453 — RIP Version 2](https://www.rfc-editor.org/rfc/rfc2453)
- [Cisco RIP overview](https://www.cisco.com/c/en/us/tech/ip/routing-information-protocol-rip/index.html)
- [Cisco IOS `show ip route`](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/iproute_pi/command/iri-cr-book/iri-s1.html)

[Back to the main README](../../README.md)
