import tkinter as tk
from tkinter import ttk, messagebox

def validar_letras(event, entry):
    valor = entry.get()
    if not all(c.isalpha() or c.isspace() for c in valor):
        messagebox.showerror("Error", "Solo se permiten letras.")
        entry.delete(0, tk.END)

def validar_numeros(event, entry):
    valor = entry.get()
    if not valor.isdigit():
        messagebox.showerror("Error", "Solo se permiten numeros enteros.")
        entry.delete(0, tk.END)

def validar_decimal(event, entry):
    valor = entry.get()
    try:
        if valor:  # Evitar error si esta vacio
            float(valor)
    except ValueError:
        messagebox.showerror("Error", "Solo se permiten numeros decimales.")
        entry.delete(0, tk.END)

def guardar():
    if (not entry_nombre.get().strip() or
        not entry_apellidos.get().strip() or
        not entry_telefono.get().strip() or
        not entry_estatura.get().strip() or
        not entry_edad.get().strip() or
        combo_genero.get() == ""):
        messagebox.showerror("Error", "Por favor, complete todos los campos.")
        return
    
    mensaje = (
        f"Nombre: {entry_nombre.get()}\n"
        f"Apellidos: {entry_apellidos.get()}\n"
        f"Telefono: {entry_telefono.get()}\n"
        f"Estatura: {entry_estatura.get()} m\n"
        f"Edad: {entry_edad.get()} anios\n"
        f"Genero: {combo_genero.get()}"
    )
    messagebox.showinfo("Datos Registrados", mensaje)

def limpiar():
    entry_nombre.delete(0, tk.END)
    entry_apellidos.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)
    entry_estatura.delete(0, tk.END)
    entry_edad.delete(0, tk.END)
    combo_genero.set("")

# Crear ventana
root = tk.Tk()
root.title("Registro de Persona")

# Campos de entrada
tk.Label(root, text="Nombre:").grid(row=0, column=0, padx=5, pady=5, sticky="e")
entry_nombre = tk.Entry(root)
entry_nombre.grid(row=0, column=1, padx=5, pady=5)
entry_nombre.bind("<KeyRelease>", lambda e: validar_letras(e, entry_nombre))

tk.Label(root, text="Apellidos:").grid(row=1, column=0, padx=5, pady=5, sticky="e")
entry_apellidos = tk.Entry(root)
entry_apellidos.grid(row=1, column=1, padx=5, pady=5)
entry_apellidos.bind("<KeyRelease>", lambda e: validar_letras(e, entry_apellidos))

tk.Label(root, text="Telefono:").grid(row=2, column=0, padx=5, pady=5, sticky="e")
entry_telefono = tk.Entry(root)
entry_telefono.grid(row=2, column=1, padx=5, pady=5)
entry_telefono.bind("<KeyRelease>", lambda e: validar_numeros(e, entry_telefono))

tk.Label(root, text="Estatura (m):").grid(row=3, column=0, padx=5, pady=5, sticky="e")
entry_estatura = tk.Entry(root)
entry_estatura.grid(row=3, column=1, padx=5, pady=5)
entry_estatura.bind("<KeyRelease>", lambda e: validar_decimal(e, entry_estatura))

tk.Label(root, text="Edad:").grid(row=4, column=0, padx=5, pady=5, sticky="e")
entry_edad = tk.Entry(root)
entry_edad.grid(row=4, column=1, padx=5, pady=5)
entry_edad.bind("<KeyRelease>", lambda e: validar_numeros(e, entry_edad))

tk.Label(root, text="Genero:").grid(row=5, column=0, padx=5, pady=5, sticky="e")
combo_genero = ttk.Combobox(root, values=["Masculino", "Femenino", "Otro"], state="readonly")
combo_genero.grid(row=5, column=1, padx=5, pady=5)

# Botones
btn_guardar = tk.Button(root, text="Guardar", command=guardar)
btn_guardar.grid(row=6, column=0, padx=5, pady=10)

btn_limpiar = tk.Button(root, text="Limpiar", command=limpiar)
btn_limpiar.grid(row=6, column=1, padx=5, pady=10)

root.mainloop()

