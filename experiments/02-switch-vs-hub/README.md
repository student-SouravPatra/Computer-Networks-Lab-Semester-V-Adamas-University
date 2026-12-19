# Experiment 2: Working of a Switch and a Hub Using Cisco Packet Tracer

## Overview

This experiment compares a Hub operating at OSI Physical Layer 1 with a Switch operating at Data Link Layer 2. The original assignment uses identical four-PC topologies to observe PDU forwarding in Cisco Packet Tracer Simulation Mode.

## Problem Statement

Design and simulate separate Hub and Switch networks, send a PDU from a source PC, and compare broadcasting with MAC-address-based forwarding.

## Aim

To differentiate the behavior of hubs and switches and establish a practical basis for LAN design choices.

## Objectives

- Explain Hub and Switch architecture.
- Observe PDU propagation in Simulation Mode.
- Understand collision domains and broadcast domains.
- Explain MAC learning and frame forwarding.
- Compare half-duplex and full-duplex operation.

## Prerequisites

- OSI Physical and Data Link layers
- Ethernet frames, MAC addresses, unicast, broadcast, and collision concepts
- Cisco Packet Tracer interface

## Tools and Technologies

- Cisco Packet Tracer
- Hub, Switch 2960-24TT, and PC end devices
- Packet Tracer Simulation Mode

## Theoretical Background

### OSI Physical and Data Link Layers

The Physical Layer carries bits and defines connectors, signaling, and electrical or optical transmission. The Data Link Layer organizes bits into frames and uses MAC addresses for local delivery.

Protocol Data Units include:

- bits or symbols at the Physical Layer
- frames at the Data Link Layer
- packets at the Network Layer
- segments or datagrams at the Transport Layer

### Hub

A hub has no MAC address table. It repeats a received electrical signal to every other active port, producing a shared collision domain and normally half-duplex operation. A hub cannot selectively forward frames.

### Switch

A switch learns source MAC addresses from received frames and builds a MAC address table mapping a MAC address to a port. A known unicast frame is forwarded only to the learned port. An unknown unicast, broadcast, or multicast may be flooded to relevant ports. This distinction is important: switches do not eliminate all broadcast traffic.

Modern switches support separate collision domains per port in full-duplex operation. PCs, switches, VLANs, and the network's broadcast boundaries determine broadcast domains.

## Network Architecture

The original diagrams use one hub or switch connected to four PCs.

| Device | Topology |
|---|---|
| Hub | 1 hub connected to PC A, B, C, and D |
| Switch | 1 switch connected to PC0, PC1, PC2, and PC3 |

## Step-by-Step Packet Tracer Procedure

1. Add a Hub or a 2960 switch and four PCs.
2. Connect each PC to the device using Copper Straight-Through cable.
3. Assign PC IP addresses as needed for the PDU.
4. Open Simulation Mode.
5. Use Simple PDU or a ping PDU from PC A/PC0.
6. Select a destination.
7. Step through the PDU events and observe each outbound link.
8. For a switch, allow the switch to learn source MAC addresses first and repeat or generate a known-unicast frame.
9. Record topology and simulation diagrams.

## Original Hub and Simulation Diagrams

<p align="center">
  <img src="./diagrams/hub-topology.png" alt="Original hub topology with one hub and four PCs" width="650">
</p>

*Original assignment: hub topology.*

<p align="center">
  <img src="./diagrams/hub-simulation.png" alt="Hub simulation showing PDU broadcast to all PCs" width="650">
</p>

*Original assignment: hub broadcasts the PDU to all connected devices.*

## Original Switch and Simulation Diagrams

<p align="center">
  <img src="./diagrams/switch-topology.png" alt="Original switch topology with one 2960 switch and four PCs" width="650">
</p>

*Original assignment: switch topology.*

<p align="center">
  <img src="./diagrams/switch-simulation.png" alt="Switch simulation selectively forwarding a PDU to PC2" width="650">
</p>

*Original assignment: switch forwarding a PDU only to the destination after MAC learning.*

## Hub vs Switch Comparison

| Basis | Hub | Switch |
|---|---|---|
| OSI layer | Layer 1 | Layer 2 |
| Forwarding | Repeats to all ports | Selectively forwards known unicast |
| Address intelligence | None | Learns source MAC addresses |
| Address table | Not used | MAC address table |
| Broadcasts/unknown unicast | Repeated everywhere | Flooded as required within the broadcast domain |
| Duplex | Usually half-duplex | Full-duplex per port in modern Ethernet |
| Collision domain | One shared domain | One per port |
| Broadcast domain | Not segmented | Not segmented by switch alone |
| Bandwidth use | Shared | Switched; more efficient |
| Cost | Lower | Higher |

## Observations

- The hub repeats the PDU to every connected port.
- The switch forwards a known unicast to a destination port.
- A switch reduces collisions between connected ports.
- Broadcast and unknown-unicast behavior must not be confused with selective known-unicast forwarding.

## Result

The original assignment observed that the hub broadcasts frames to all ports, while the switch selectively forwards the PDU to the destination after MAC learning.

This repository includes the assignment diagrams but does not claim independent execution of a new Packet Tracer project unless a live `.pkt` verification is added.

## Advantages and Limitations

Hub advantages are low cost and simple operation. Limitations are shared bandwidth, half-duplex operation, collisions, and unnecessary traffic.

Switch advantages are segmentation of collision domains, MAC-based forwarding, full-duplex operation, and better bandwidth utilization. Limitations include higher cost and continued flooding of broadcasts and unknown unicast frames.

## Common Errors

- Calling a switch a broadcast-free device.
- Assuming switches always eliminate broadcast domains.
- Forgetting to allow MAC learning before testing known-unicast forwarding.
- Using a hub in a modern high-throughput LAN.
- Mislabeling Layer 1 and Layer 2 behavior.

## Learning Outcomes

The student should explain hub broadcasting, switch MAC learning, collision domains, broadcast domains, unicast forwarding, and full-duplex versus half-duplex operation.

## Conclusion

Hubs repeat every received frame and create a shared collision domain. Switches learn MAC addresses and forward known unicast frames selectively, but broadcasts and unknown unicast frames can still be flooded within the broadcast domain.

## Original Assignment PDF

[Experiment-02-Switch-vs-Hub.pdf](./Experiment-02-Switch-vs-Hub.pdf)

## References

- [IEEE 802.1D bridging](https://www.ieee802.org/1/)
- [IEEE 802.3 Ethernet](https://www.ieee802.org/3/)
- [Cisco Ethernet Switching](https://www.cisco.com/c/en/us/products/switches/index.html)

[Back to the main README](../../README.md)
