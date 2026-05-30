from tkinter import *
ventana = Tk()
ventana.title("SIMS - Sistema Hospitalario")
ventana.geometry("600x400")
titulo = Label(
    ventana,
    text="SISTEMA INTEGRAL DE INFORMACIÓN MÉDICA",
    font=("Arial",18,"bold")
)
titulo.pack(pady=20)
subtitulo = Label(
    ventana,
    text="Centro de Registro Clínico",
    font=("Arial",12)
)
subtitulo.pack()
Label(
    ventana,
    text="Nombre del Paciente"
).pack()
entrada_nombre = Entry(
    ventana,
    width=40
)
entrada_nombre.pack(pady=10)
def ingresar():
    nombre = entrada_nombre.get()
    print(nombre)
Button(
    ventana,
    text="Guardar Nombre",
    command=ingresar
).pack(pady=20)
ventana.mainloop()