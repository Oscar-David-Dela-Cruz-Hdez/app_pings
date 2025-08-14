

"""
import os
import time

def recolectar():
    with open("C:/Users/DELL/OneDrive/Escritorio/python/Registro.txt", "a") as f:
        f.write("Sistema activo: " + time.ctime() + "\n")

while True:
    recolectar()
    time.sleep(20)
# Este script recolecta información del sistema cada 20 segundos y la guarda en un archivo de texto de manera local.
    """

"""
#aqui recolecta informacion de manera global
import os
import time

def recolectar():
    script_dir = os.path.dirname(os.path.abspath(__file__))

    registro_path = os.path.join(script_dir, "Registro.txt")

    with open(registro_path, "a") as f:
        f.write("Sistema activo: " + time.ctime() + "\n")

while True:
    recolectar()
    time.sleep(20)
"""
"""
import psutil
import logging
import time

logging.basicConfig(
    filename='aplicaciones_abiertas.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

procesos_anteriores = set(p.name() for p in psutil.process_iter())

while True:
    procesos_actuales = set(p.name() for p in psutil.process_iter())
    nuevos_procesos = procesos_actuales - procesos_anteriores
    for proceso in nuevos_procesos:
        logging.info(f"se abrio: {proceso}")
    procesos_anteriores = procesos_actuales
    time.sleep(5)  
# Esto solo registra que exes se ejecutan.
"""

import psutil
import logging
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
import threading

logging.basicConfig(
    filename='monitor_sistema.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

# === Monitoreo de procesos ===
def monitor_procesos():
    procesos_anteriores = set(p.name() for p in psutil.process_iter())
    while True:
        procesos_actuales = set(p.name() for p in psutil.process_iter())
        nuevos_procesos = procesos_actuales - procesos_anteriores
        for proceso in nuevos_procesos:
            logging.info(f"se abrio: {proceso}")
        procesos_anteriores = procesos_actuales
        time.sleep(10)

# === Monitoreo de archivos ===
class ManejadorDeArchivos(FileSystemEventHandler):
    def on_modified(self, event):
        if not event.is_directory:
            logging.info(f"se modifico: {event.src_path}")

    def on_created(self, event):
        logging.info(f"se creo : {event.src_path}")

    def on_deleted(self, event):
        logging.info(f"se elimino: {event.src_path}")

def monitor_varias_rutas(rutas):
    observadores = []
    for ruta in rutas:
        try:
            observador = Observer()
            observador.schedule(ManejadorDeArchivos(), path=ruta, recursive=True)
            observador.start()
            observadores.append(observador)
            logging.info(f"Monitoreando: {ruta}")
        except Exception as e:
            logging.error(f"Error al monitorear {ruta}: {e}")

    try:
        while True:
            time.sleep(5)
    except KeyboardInterrupt:
        for obs in observadores:
            obs.stop()
        for obs in observadores:
            obs.join()

# === Inicio del sistema ===
if __name__ == "__main__":
    carpetas_a_monitorear = [
        r"C:\Users\DELL\OneDrive\Escritorio",
        r"C:\Users\DELL\OneDrive\Documentos",
        r"C:\Users\DELL\Downloads",
        r"C:\Users\DELL\Documents"
    ]

    hilo_procesos = threading.Thread(target=monitor_procesos)
    hilo_procesos.daemon = True
    hilo_procesos.start()

    monitor_varias_rutas(carpetas_a_monitorear)
