import os
from Comprension import Ingresos
from Logica import Dices

L=""
respuesta=" "
salida="return"

def Inicio():
    bucle()

def bucle():
    while respuesta!=salida:
        os("cls")
        print("Escriba una de las opciones")
        L = input("Ayuda, 1,2,3")
        opciones(L)

def opciones(Recurso):
    match Recurso:
        case "Ayuda":
            Listado=["1 = Matematicas\n", "2 = Dados\n", "3 = \n"]
            for i in range(len(Listado)):
                print(Listado[i])
        case "1":
            Ingresos.lectura()
        case "2": 
            Dices.Seleccion()
        case "3":
            None

def submenu(ValorBase):
    match ValorBase:
        case "1":
            None
        case "2": 
            None
        case "3":
            None
