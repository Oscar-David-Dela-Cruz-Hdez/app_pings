from scapy.all import sniff, ICMP

def detectar_ping(pkt):
    if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:  # ICMP type 8 = Echo Request (ping)
        print(f"[!] Ping detectado desde: {pkt[0][1].src}")

print("Esperando pings... (Presiona Ctrl+C para salir)")
sniff(filter="icmp", prn=detectar_ping, store=0)