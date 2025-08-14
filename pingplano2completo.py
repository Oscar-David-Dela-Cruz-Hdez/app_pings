from scapy.all import sniff, ICMP
from plyer import notification
from datetime import datetime
import os
import sys

def detectar_ping(pkt):
    if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:  # Echo Request
        origen = pkt[0][1].src
        hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        mensaje = f"Ping recibido de {origen} a las {hora}"
        print(mensaje)

        # Enviar notificación en Windows
        notification.notify(
            title="Ping detectado",
            message=mensaje,
            timeout=5
        )

def correr_sniffer():
    try:
        sniff(filter="icmp", prn=detectar_ping, store=0)
    except PermissionError:
        notification.notify(
            title="Error",
            message="Debes ejecutar como administrador.",
            timeout=6
        )
        sys.exit(1)

if __name__ == "__main__":
    correr_sniffer()