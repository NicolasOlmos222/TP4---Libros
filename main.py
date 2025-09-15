'''
Crear un formulario para poder ingresar:
    - Nombre
    - Edad
    - Dinero disponible
    - Cuenta bancaria (Bancor, Macro, ETC)
    - Descuento disponible (25%, 30%, 50%)
'''
import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Datos Bancarios")
ventana.geometry("600x800")

def registro():
    ventana_registro = tk.Toplevel(ventana)
    ventana_registro.geometry("400x400")

    etiqueta_nombre = tk.Label(ventana_registro, text="Nombre:")
    etiqueta_nombre.place(x=30,y=30)
    entrada_nombre = tk.Entry(ventana_registro)
    entrada_nombre.place(x=110,y=30)

    etiqueta_dinero = tk.Label(ventana_registro, text="Dinero:")
    etiqueta_dinero.place(x=30,y=60)
    entrada_dinero = tk.Entry(ventana_registro)
    entrada_dinero.place(x=110,y=60)

    etiqueta_cuenta = tk.Label(ventana_registro, text="Banco:")
    etiqueta_cuenta.place(x=30,y=90)
    entrada_cuenta = ttk.Combobox(ventana_registro,
                                state="readonly",
                                values=["Bancor", "Macro", "Santa Fe", "BBVA"]
                                )
    entrada_cuenta.place(x=110,y=90)

    etiqueta_descuento = tk.Label(ventana_registro, text="Descuento:")
    etiqueta_descuento.place(x=30,y=120)
    entrada_descuento = ttk.Combobox(ventana_registro,
                                    state="readonly",
                                    values=["10%", "25%", "40%", "50%"]
                                    )
    entrada_descuento.place(x=110,y=120)

    def enviar():
        nombre = entrada_nombre.get()
        edad = 15
        dinero = entrada_dinero.get()
        banco = entrada_cuenta.get()
        descuento = entrada_descuento.get()
    
    boton_registrar = tk.Button(ventana_registro, text="Registrar", command=enviar)
    boton_registrar.place(x=60,y=150)

boton_registro = tk.Button(ventana, text="Registrar", command=registro)
boton_registro.place(x=30,y=30)


ventana.mainloop()