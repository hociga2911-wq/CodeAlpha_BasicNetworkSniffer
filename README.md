# Basic Network Sniffer

## Project Overview

This project is a Basic Network Sniffer developed using Python and the Scapy library. It captures live network packets and displays important information such as the source IP address, destination IP address, protocol, packet length, and payload.

## Features

- Capture live network packets
- Display Source IP Address
- Display Destination IP Address
- Identify Protocol (TCP, UDP, ICMP)
- Display Packet Length
- Display Packet Payload
- Show Packet Capture Time

## Technologies Used

- Python 3.14
- Scapy

## Installation

1. Install Python.
2. Install Scapy:

```bash
python -m pip install scapy
```

3. Install Npcap (Windows).

## Run the Program

```bash
python sniffer.py
```

## Sample Output

```
Packet #1
Time: 13:41:46
Source IP: 167.82.62.172
Destination IP: 194.168.19.104
Protocol: TCP
Packet Length: 1514 bytes
Payload: b'...'
```

## Learning Outcomes

- Learned how network packets are captured.
- Understood IP packets and protocols.
- Worked with the Scapy library.
- Gained practical experience in packet analysis.

## Author

Your Name