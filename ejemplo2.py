import logging
import time
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler

logging.basicConfig(
    filename='archivos_usuario_oscar.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

class MonitoreoArchivos(FileSystemEventHandler):
    def on_modified(self, event):
        logging.info(f"Archivo modificado: {event.src_path}")

    def on_created(self, event):
        logging.info(f"Archivo creado o abierto: {event.src_path}")

ruta_a_monitorear = "C:\\Users\\DELL\\Escritorio"

observer = Observer()
observer.schedule(MonitoreoArchivos(), path=ruta_a_monitorear, recursive=True)
observer.start()

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    observer.stop()
observer.join()
