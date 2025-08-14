from scapy.all import sniff, ICMP
from plyer import notification
from datetime import datetime

def detectar_ping(pkt):
    if pkt.haslayer(ICMP) and pkt[ICMP].type == 8:  # Echo request (ping)
        origen = pkt[0][1].src
        hora = datetime.now().strftime("%H:%M:%S")
        mensaje = f"Ping recibido de {origen} a las {hora}"
        print(mensaje)

        # Enviar notificación
        notification.notify(
            title="Ping detectado",
            message=mensaje,
            timeout=5
        )

print("Escuchando pings... (Presiona Ctrl+C para salir)")
sniff(filter="icmp", prn=detectar_ping, store=0)