import tkinter as tk

def click_boton(valor):
    actual = entrada.get()
    entrada.delete(0, tk.END)
    entrada.insert(0, actual + valor)

def borrar():
    entrada.delete(0, tk.END)

def calcular():
    try:
        resultado = str(eval(entrada.get()))
        entrada.delete(0, tk.END)
        entrada.insert(0, resultado)
    except:
        entrada.delete(0, tk.END)
        entrada.insert(0, "Error")

# Ventana principal
ventana = tk.Tk()
ventana.title("Calculadora Básica")
ventana.geometry("300x400")

# Campo de entrada
entrada = tk.Entry(ventana, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
entrada.pack(fill="both", padx=10, pady=10)

# Botones
botones = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("0", ".", "=", "+"),
]

for fila in botones:
    frame = tk.Frame(ventana)
    frame.pack(expand=True, fill="both")
    for texto in fila:
        if texto == "=":
            b = tk.Button(frame, text=texto, font=("Arial", 18), command=calcular)
        else:
            b = tk.Button(frame, text=texto, font=("Arial", 18), command=lambda t=texto: click_boton(t))
        b.pack(side="left", expand=True, fill="both")

# Botón de borrar
frame_borrar = tk.Frame(ventana)
frame_borrar.pack(expand=True, fill="both")
borrar_btn = tk.Button(frame_borrar, text="C", font=("Arial", 18), command=borrar)
borrar_btn.pack(side="left", expand=True, fill="both")

ventana.mainloop()
