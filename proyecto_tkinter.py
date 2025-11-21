import tkinter as tk
from tkinter import ttk
from datetime import datetime
from tkcalendar import DateEntry

# ----------------- DISEÑOS -------------------


# ----------------- FUNCIONES -----------------
def actualizar_reloj():
    """Actualiza la hora del reloj cada segundo"""
    hora_actual = datetime.now().strftime("%H:%M:%S")
    label_reloj.config(text=hora_actual)
    ventana.after(1000, actualizar_reloj)

def actualizar_fecha():
    """Actualiza la fecha en la interfaz"""
    fecha_actual = datetime.now().strftime("%d/%m/%Y")
    label_fecha.config(text=fecha_actual)
    ventana.after(1000, actualizar_fecha)

def agregar_tarea():
    """Agrega una tarea al cuadro de texto"""
    dia = cal.get()
    hora = combo_horas.get()
    minuto = combo_horas2.get()
    tarea = entrada_tarea.get().strip()
    if tarea:
        texto_tareas.insert(tk.END, f"{dia} - {hora}:{minuto} -  {tarea}\n")
        entrada_tarea.delete(0, tk.END)
    else:
        texto_tareas.insert(tk.END, f"[!] Debes escribir una tarea.\n")

def limpiar_tareas():
    """Limpia el cuadro de texto"""
    texto_tareas.delete(1.0, tk.END)

# ----------------- VENTANA PRINCIPAL -----------------
ventana = tk.Tk()
ventana.title("Agenda Diaria")
ventana.geometry("600x400")
ventana.resizable(True, True)
ventana.configure(bg="medium turquoise")

# ----------------- RELOJ -----------------
label_titulo = tk.Label(ventana, text="🕒 Agenda Diaria", font=("Arial", 16, "bold"))
label_titulo.pack(pady=5)

label_reloj = tk.Label(ventana, text="", font=("Arial", 14), fg="blue")
label_reloj.pack(pady=5)

# ----------------- FECHA -----------------
label_fecha = tk.Label(ventana, text="", font=("Arial", 12))
label_fecha.pack(pady=5)

actualizar_reloj()  # iniciar reloj
actualizar_fecha()  # iniciar fecha

# ----------------- SECCIÓN AGREGAR TAREA -----------------
frame_tarea = tk.Frame(ventana)
frame_tarea.pack(pady=10)
frame_tarea.configure(bg="dark olive green")

tk.Label(frame_tarea, text="Hora:").grid(row=0, column=0, padx=5)
tk.Label(frame_tarea, text="Fecha:").grid(row=1, column=0, padx=5)

# Calendario
cal = DateEntry(frame_tarea, width=12, background='darkblue',
                foreground='white', borderwidth=2, date_pattern='dd/mm/yyyy')
cal.grid(row=1, column=1, padx=5)

# Función para obtener la fecha seleccionada
def obtener_fecha():
    fecha = cal.get()
    print(f"Fecha seleccionada: {fecha}")

# Lista desplegable de horas
lista_horas = []
lista_minutos = []

for i in range(0,24):
    lista_horas.append(i)

for i in range(0,60):
    lista_minutos.append(i)

#horas = [f"{h:02d}:00" for h in range(24)]

combo_horas = ttk.Combobox(frame_tarea, values=lista_horas)
combo_horas.current(datetime.now().hour)  # hora actual por defecto
combo_horas.grid(row=0, column=1, padx=1)
combo_horas2 = ttk.Combobox(frame_tarea, values=lista_minutos)
combo_horas2.current(datetime.now().hour)
combo_horas2.grid(row=0, column=2, padx=1)


# Botón para agregar tarea
tk.Label(frame_tarea, text="Tarea:").grid(row=3, column=0, padx=5)
entrada_tarea = tk.Entry(frame_tarea,text="ingresar texto" , width=20)
entrada_tarea.grid(row=3, column=1, padx=5)

agregar_boton = tk.Button(frame_tarea, text="Agregar", command=agregar_tarea, bg="#c0ffc0")
agregar_boton.grid(row=3, column=2, padx=5)

# ----------------- CUADRO DE TAREAS CON SCROLL -----------------
frame_texto = tk.Frame(ventana)
frame_texto.pack(fill="both", expand=True, padx=10, pady=10)

scroll = tk.Scrollbar(frame_texto)
scroll.pack(side=tk.RIGHT, fill=tk.Y)

texto_tareas = tk.Text(frame_texto, height=12, width=50, yscrollcommand=scroll.set)
texto_tareas.pack(side=tk.LEFT, fill="both", expand=True)
scroll.config(command=texto_tareas.yview)

# ----------------- BOTÓN LIMPIAR -----------------
boton_limpiar = tk.Button(ventana, text="🧹 Limpiar todo", command=limpiar_tareas, bg="#ffcccc")
boton_limpiar.pack(pady=5)

# ----------------- INICIAR -----------------
ventana.mainloop()