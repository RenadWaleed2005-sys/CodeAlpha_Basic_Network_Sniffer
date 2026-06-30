import scapy.all as scapy

def analyze_packet(packet):
    if packet.haslayer(scapy.IP):
        src_ip = packet[scapy.IP].src
        dst_ip = packet[scapy.IP].dst
        protocol = packet[scapy.IP].proto
        
        if packet.haslayer(scapy.TCP):
            proto_type = "TCP"
        elif packet.haslayer(scapy.UDP):
            proto_type = "UDP"
        elif packet.haslayer(scapy.ICMP):
            proto_type = "ICMP"
        else:
            proto_type = f"Protocol-{protocol}"
            
        print(f"[*] Live Packet: {src_ip} ----> {dst_ip} | Type: {proto_type}")
        
        if packet.haslayer(scapy.Raw):
            payload_data = packet[scapy.Raw].load
            print(f"    [Raw Data]: {payload_data[:80]}")
            print("-" * 50)

print("==================================================")
print("          CodeAlpha - Basic Network Sniffer       ")
print("==================================================")
print("[*] Sniffer is running... Press Ctrl+C to stop.\n")

try:
    scapy.sniff(prn=analyze_packet, store=False)
except KeyboardInterrupt:
    print("\n[-] Sniffer stopped by user.")
except PermissionError:
    print("\n[!] Error: You must run this script as root/administrator!")

