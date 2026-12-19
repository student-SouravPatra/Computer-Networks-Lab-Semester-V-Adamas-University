# Computer Networks Laboratory – Semester V | ADAMAS UNIVERSITY

### Semester V | Adamas University

[![Python](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Cisco Packet Tracer](https://img.shields.io/badge/Cisco-Packet%20Tracer-1BA0D7)](https://www.netacad.com/courses/packet-tracer)
[![Computer Networks](https://img.shields.io/badge/Computer-Networks-4B5563)](./docs/NETWORKING-FUNDAMENTALS.md)
[![TCP/IP](https://img.shields.io/badge/TCP%2FIP-Protocols-2563EB)](./docs/TCP-VS-UDP.md)
[![Socket Programming](https://img.shields.io/badge/Socket-Programming-7C3AED)](./experiments/05-tcp-client-server/)
[![Markdown](https://img.shields.io/badge/Docs-Markdown-000000?logo=markdown&logoColor=white)](./docs/)
[![PDF Documentation](https://img.shields.io/badge/Documentation-PDF-BD3535)](./experiments/)

A structured collection of six Computer Networks laboratory experiments for Semester V at Adamas University. The repository combines the original assignment PDFs with reproducible Python socket implementations, Cisco routing concepts, command references, technical explanations, and the original laboratory index.

## Academic Information

| Property | Details |
|---|---|
| Author | Sourav Patra |
| University | Adamas University |
| School | School of Engineering and Technology |
| Programme | B.Tech CSE (Artificial Intelligence and Machine Learning) |
| Semester | V |
| Subject | Computer Networks Lab |
| Course code | CSE12128 |
| Total experiments | 6 |

## Table of Contents

- [Laboratory Index](#laboratory-index)
- [Experiment Directory](#experiment-directory)
- [Technologies and Tools](#technologies-and-tools)
- [Networking Concepts Covered](#networking-concepts-covered)
- [Repository Structure](#repository-structure)
- [Getting Started](#getting-started)
- [Running the Implementations](#running-the-implementations)
- [Learning Outcomes](#learning-outcomes)
- [Technical Documentation](#technical-documentation)
- [References](#references)
- [Author](#author)
- [Academic Disclaimer](#academic-disclaimer)

<h2>Laboratory Index</h2>

<p align="center">
  <a href="./assets/index/Computer-Networks-Laboratory-Index.png">
    <img
      src="./assets/index/Computer-Networks-Laboratory-Index.png"
      alt="Computer Networks Laboratory Index - Adamas University"
      width="650"
    />
  </a>
</p>

<p align="center">
  <em>Computer Networks Laboratory — Semester V, Adamas University</em>
</p>

The public index copy redacts the university roll number and faculty signatures. The unmodified source is retained only in `.private/` and is excluded from Git.

## Experiment Directory

| No. | Experiment | Core Concepts | Documentation | PDF | Implementation |
|---:|---|---|---|---|---|
| 01 | Study of Different Types of Cables and Their Applications | Transmission media, copper, fiber, RJ-45 | [README](./experiments/01-networking-cables/README.md) | [PDF](./experiments/01-networking-cables/Experiment-01-Networking-Cables.pdf) | — |
| 02 | Working of a Switch and a Hub Using Cisco Packet Tracer | OSI Layers 1–2, MAC forwarding, collision domains | [README](./experiments/02-switch-vs-hub/README.md) | [PDF](./experiments/02-switch-vs-hub/Experiment-02-Switch-vs-Hub.pdf) | [Diagrams](./experiments/02-switch-vs-hub/diagrams/) |
| 03 | Study of Basic Network Commands | IP configuration, ping, ARP, DNS, routing | [README](./experiments/03-network-commands/README.md) | [PDF](./experiments/03-network-commands/Experiment-03-Network-Commands.pdf) | — |
| 04 | Distance Vector Routing Using RIP | RIPv2, Bellman-Ford, routing tables, serial links | [README](./experiments/04-distance-vector-routing-rip/README.md) | [PDF](./experiments/04-distance-vector-routing-rip/Experiment-04-RIP-Routing.pdf) | [Configurations](./experiments/04-distance-vector-routing-rip/configurations/) |
| 05 | TCP Client-Server Communication in Python | TCP, sockets, handshake, acknowledgements | [README](./experiments/05-tcp-client-server/README.md) | [PDF](./experiments/05-tcp-client-server/Experiment-05-TCP-Client-Server.pdf) | [server.py](./experiments/05-tcp-client-server/server.py) · [client.py](./experiments/05-tcp-client-server/client.py) |
| 06 | UDP-Based Echo Server and Client Using Python Sockets | UDP, datagrams, echo, timeout handling | [README](./experiments/06-udp-echo-server/README.md) | [PDF](./experiments/06-udp-echo-server/Experiment-06-UDP-Echo-Server.pdf) | [udp_server.py](./experiments/06-udp-echo-server/udp_server.py) · [udp_client.py](./experiments/06-udp-echo-server/udp_client.py) |

## Technologies and Tools

- Python 3 and the standard `socket` module
- Cisco Packet Tracer
- Windows PowerShell and Command Prompt
- Linux and macOS command-line environments
- Cisco IOS CLI
- Markdown and PDF documentation

## Networking Concepts Covered

- Transmission media and cable categories
- Hubs, switches, MAC learning, unicast forwarding, and broadcasting
- IPv4 addressing, subnet masks, gateways, DHCP, and DNS
- ICMP, ARP, neighbor discovery, ports, and TCP connection states
- Distance vector routing and RIPv2
- TCP reliable stream communication
- UDP datagram communication and timeout handling

## Repository Structure

```text
D:\cn\
├── README.md
├── .gitignore
├── assets/
│   └── index/
│       └── Computer-Networks-Laboratory-Index.png
├── experiments/
├── docs/
├── .private/
└── .work/
```

## Getting Started

1. Install Python 3 and Visual Studio Code.
2. Clone the repository and open the root folder.
3. Read the experiment README for its aim and procedure.
4. Use localhost examples only for socket testing.
5. Cisco Packet Tracer is required only for Experiments 2 and 4.

See [SETUP-GUIDE.md](./docs/SETUP-GUIDE.md) for platform-specific instructions.

## Running the Implementations

### TCP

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

### UDP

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

## Learning Outcomes

- Distinguish guided transmission media and compare network cable categories.
- Explain Layer 1 hub behavior and Layer 2 switch forwarding.
- Diagnose a host using standard operating-system network commands.
- Configure and verify a small RIPv2 routing topology.
- Implement and test TCP and UDP socket communication in Python.
- Interpret original laboratory output and distinguish simulated from live results.

## Technical Documentation

- [Networking Fundamentals](./docs/NETWORKING-FUNDAMENTALS.md)
- [Network Commands Reference](./docs/NETWORK-COMMANDS-REFERENCE.md)
- [TCP vs UDP](./docs/TCP-VS-UDP.md)
- [Setup Guide](./docs/SETUP-GUIDE.md)

## References

- [Python `socket` module documentation](https://docs.python.org/3/library/socket.html)
- [Cisco Networking Academy Packet Tracer](https://www.netacad.com/courses/packet-tracer)
- [Cisco IOS IP Routing: RIP Configuration](https://www.cisco.com/c/en/us/support/docs/ip/routing-information-protocol-rip/13769-5.html)
- [RFC 791 — Internet Protocol](https://www.rfc-editor.org/rfc/rfc791)
- [RFC 792 — Internet Control Message Protocol](https://www.rfc-editor.org/rfc/rfc792)
- [RFC 793 — Transmission Control Protocol](https://www.rfc-editor.org/rfc/rfc793)
- [RFC 2453 — RIP Version 2](https://www.rfc-editor.org/rfc/rfc2453)
- [RFC 768 — User Datagram Protocol](https://www.rfc-editor.org/rfc/rfc768)

## Author

**Sourav Patra**  
B.Tech CSE (Artificial Intelligence and Machine Learning)  
Adamas University

## Academic Disclaimer

This repository is for academic and educational use. Packet Tracer illustrations and screenshots labeled as simulated or prepared examples are not claimed to be independently captured live results unless explicitly identified as such. The original assignment PDFs remain the primary source of truth.
