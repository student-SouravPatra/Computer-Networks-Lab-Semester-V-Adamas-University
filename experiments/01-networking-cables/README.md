# Experiment 1: Study of Different Types of Cables and Their Applications

## Overview

This experiment studies physical transmission media used in networking and data communication, including copper twisted-pair cable, coaxial cable, fiber optic cable, Ethernet categories, USB cables, and electrical power cables.

## Problem Statement

Identify, classify, and compare networking and peripheral cables based on construction, bandwidth, transmission speed, distance, interference resistance, cost, advantages, limitations, and applications.

## Aim

To study different cables and their construction, characteristics, working principles, and practical applications.

## Objectives

- Identify and classify guided and peripheral cable types.
- Understand internal construction and signal transmission.
- Compare cables by bandwidth, cost, speed, and distance.
- Select a suitable cable for a given network requirement.
- Distinguish networking cables from USB and electrical power cables.

## Prerequisites

- Basic understanding of bits, signals, electromagnetic interference, and network interfaces.
- Familiarity with Ethernet, RJ-45, USB, and fiber connectors.

## Tools and Technologies

- Cisco Packet Tracer or GNS3 for conceptual visualization
- Presentation or diagram tools for cable illustrations
- Microsoft Word for report documentation

## Theoretical Background

### Guided Transmission Media

Guided media confine signals to a physical transmission path. In this experiment, twisted-pair and coaxial cables carry electrical signals, while fiber optic cables carry modulated light pulses.

### Twisted Pair

Twisted-pair cable contains insulated copper conductors arranged in pairs. Twisting reduces electromagnetic pickup and the cancellation of equal-and-opposite signals reduces crosstalk.

- **UTP:** No overall metallic shielding. It is lightweight and economical and is widely used in Ethernet LANs.
- **STP:** Metallic shielding improves immunity to external noise and pair-to-pair interference. It is more expensive and may require appropriate grounding.

Ethernet twisted-pair links normally terminate in an **RJ-45** connector. RJ-45 is an 8-position modular connector and should not be confused with the smaller RJ-11 telephone connector.

### Coaxial Cable

A coaxial cable has a central conductor, dielectric insulation, a braided or foil shield, and an outer jacket. The shield provides good noise immunity and defined characteristic impedance, commonly 75 ohms for CATV or 50 ohms for RF and older 10BASE2/10BASE5 Ethernet designs.

### Fiber Optic Cable

Fiber carries light in a glass or plastic core.

- **Single-mode fiber:** Very small core and a laser source; supports very long-haul and high-bandwidth links.
- **Multimode fiber:** Larger core and commonly LEDs or VCSELs; used for shorter building and data-center links. Its distance depends on the data rate and optical standard.

Fiber is immune to electromagnetic interference and does not conduct electricity, but connector alignment and optical transceiver cost require care.

### Ethernet Cable Categories

| Cable type | Medium | Construction | Typical Ethernet bandwidth | Typical distance | Interference resistance | Relative cost | Typical applications |
|---|---|---|---|---|---|---|---|
| Cat 5e | Copper twisted pair | UTP or STP, 4 pairs | 1 Gbps on up to 100 m for 1000BASE-T | 100 m channel | Moderate | Low | Office/home Ethernet |
| Cat 6 | Copper twisted pair | 4 pairs; improved NEXT/return loss | 1 Gbps at 100 m; 10 Gbps to 55 m for 10GBASE-T in valid channels | 55–100 m depending on standard | Higher | Medium | Enterprise LANs, 10-Gbps short runs |
| Cat 7 | Shielded copper twisted pair | 4 individually screened pairs plus shield | 10 Gbps at 100 m for ISO/IEC channel definitions | 100 m channel | High | High | Shielded structured cabling |
| Coaxial | Copper concentric conductors | Central conductor plus shield | Depends on RF/Ethernet standard | Standard-dependent | High for an unbalanced link | Medium | CATV, broadband, legacy Ethernet |
| Multimode fiber | Glass/plastic optical core | Two-fiber or duplex optical link | 1–100+ Gbps, standard-dependent | Tens of meters to several kilometers | Excellent | Medium/high | Campus and data-center links |
| Single-mode fiber | Glass optical core | Small core, laser optical source | 10–400+ Gbps, standard-dependent | Kilometers or longer | Excellent | Medium/high | WAN, backbone, metro links |

The distance and rate values must be qualified by the relevant cable category and Ethernet or fiber standard. They are not universal cable properties.

## USB and Power Cables

**USB** is primarily a peripheral data and power interface, not the structured LAN medium between Ethernet switches and hosts. USB standards differ in connector, voltage, current, and data rate.

**Power cable** carries electrical energy from an outlet or power supply to equipment. It is not used to carry Ethernet frames, although it can run near data cables and proper separation reduces induced interference.

## Working Principles

Electrical cables modulate voltage or current. Fiber transmits modulated light. Ethernet equipment implements encoding and framing on the selected medium. Distance and data rate are limited by attenuation, dispersion, crosstalk, electromagnetic noise, and the applicable standard.

## Comparison

| Feature | UTP | STP | Coaxial | Fiber |
|---|---|---|---|---|
| Transmission | Electrical | Electrical | Electrical | Light |
| EMI resistance | Moderate | High | High | Excellent |
| Cost | Low | Medium | Medium | High |
| Typical distance | Up to 100 m for Ethernet copper channels | Up to 100 m for Ethernet copper channels | Standard-dependent | Building to long-haul |
| Typical use | LAN | Industrial/noisy LAN | CATV/RF/legacy LAN | Backbone, WAN, data center |

## Procedure

1. Classify the cable or connector by medium and construction.
2. Identify the conductor, shielding, jacket, and connector.
3. Determine whether it carries Ethernet data, USB data/power, RF/coaxial signals, or electrical power.
4. Record its category or standard, bandwidth, and maximum applicable distance.
5. Compare EMI resistance, cost, and real-world applications.
6. Select the medium according to distance, bandwidth, environment, and cost.

## Observations

- UTP is the common economical choice for short LAN links.
- STP and shielded Ethernet categories improve noise immunity.
- Fiber supports longer distances and is unaffected by electromagnetic interference.
- Coaxial cable provides a controlled-impedance RF path and is widely used for CATV and broadband.
- USB and power cables serve peripheral or electrical functions and are not substitutes for structured Ethernet cabling.

## Advantages

- UTP: economical, flexible, easy to install.
- STP: improved noise resistance.
- Coaxial: good shielding and controlled impedance.
- Fiber: high bandwidth, low attenuation, and strong EMI isolation.

## Limitations

- Copper: distance limits, EMI, attenuation, and crosstalk.
- Shielded cable: higher cost and grounding requirements.
- Fiber: connector precision and optical/equipment cost.
- USB/power: interface-specific distance and power constraints.

## Practical Applications

LAN structured cabling, telephone networks, CATV, campus backbones, data centers, WAN links, peripherals, mobile charging, servers, and network power distribution.

## Common Errors and Troubleshooting

- Confusing Cat 6 and Cat 7 performance: the installed channel and standard determine the measured rate.
- Using an RJ-11 telephone plug for an Ethernet port.
- Bending fiber below its minimum bend radius.
- Ignoring EMI sources near UTP cables.
- Mistaking USB or power cables for Ethernet cables.

## Learning Outcomes

The student should be able to classify cable media, explain construction and interference control, compare standardized Ethernet categories, and select an appropriate medium for a practical network requirement.

## Conclusion

The assignment concludes that cable selection depends on rate, distance, noise environment, construction, connector, and cost. The original assignment combines networking cables with USB and power cables, while these three groups should remain technically distinct.

## Result

The cable types and applications stated in the original PDF were identified and compared. No physical cable testing or independent performance measurement is claimed.

## Original Assignment PDF

[Experiment-01-Networking-Cables.pdf](./Experiment-01-Networking-Cables.pdf)

## References

- [IEEE 802.3 Ethernet](https://www.ieee802.org/3/)
- [ANSI/TIA-568 structured cabling](https://tiaonline.org/)
- [USB-IF USB specifications](https://www.usb.org/documents)
- [Cisco Networking Media Types](https://www.cisco.com/)

[Back to the main README](../../README.md)
