import psutil

def mostrar_puertos_ocupados():
    conexiones = psutil.net_connections()
    
    print(f"{'PROTO':<6} {'LOCAL':<25} {'REMOTO':<25} {'ESTADO':<13} {'PID':<7} {'PROCESO'}")
    print("-" * 90)
    
    for conn in conexiones:
        laddr = f"{conn.laddr.ip}:{conn.laddr.port}" if conn.laddr else ""
        raddr = f"{conn.raddr.ip}:{conn.raddr.port}" if conn.raddr else ""
        pid = conn.pid or "-"
        try:
            proceso = psutil.Process(conn.pid).name() if conn.pid else "-"
        except (psutil.NoSuchProcess, psutil.AccessDenied):
            proceso = "Acceso denegado"

        print(f"{conn.type:<6} {laddr:<25} {raddr:<25} {conn.status:<13} {pid:<7} {proceso}")

if __name__ == "__main__":
    mostrar_puertos_ocupados()