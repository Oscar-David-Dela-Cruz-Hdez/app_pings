import tkinter as tk

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Mi primera ventana")
ventana.geometry("300x200")  # Ancho x Alto

# Etiqueta
etiqueta = tk.Label(ventana, text="¡Hola, Oscar!")
etiqueta.pack(pady=20)

# Botón
def al_hacer_click():
    etiqueta.config(text="¡Has hecho clic!")

boton = tk.Button(ventana, text="Haz clic", command=al_hacer_click)
boton.pack()

# Ejecutar la ventana
ventana.mainloop()
