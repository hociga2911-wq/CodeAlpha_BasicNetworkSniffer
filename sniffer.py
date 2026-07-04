from scapy.all import sniff
from scapy.layers.inet import IP
from datetime import datetime

packet_number = 0

protocols = {
    1: "ICMP",
    6: "TCP",
    17: "UDP"
}

def packet_callback(packet):
    global packet_number
    packet_number += 1

    if packet.haslayer(IP):
        print("=" * 60)
        print(f"Packet #{packet_number}")
        print("Time:", datetime.now().strftime("%H:%M:%S"))
        print("Source IP:", packet[IP].src)
        print("Destination IP:", packet[IP].dst)

        proto = protocols.get(packet[IP].proto, str(packet[IP].proto))
        print("Protocol:", proto)

        print("Packet Length:", len(packet), "bytes")

        payload = bytes(packet.payload)
        print("Payload:", payload[:40], "...")

print("========== BASIC NETWORK SNIFFER ==========")
sniff(prn=packet_callback, count=10)