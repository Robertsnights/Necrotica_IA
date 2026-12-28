Atributos= []

def __init__(self, nombre, contrasenia, Grado, especialidad, estado):
    self.nombre = nombre
    self.contrasenia = contrasenia
    self.Grado = Grado
    self.especialidad = especialidad
    self.estado = estado
    Atributos.append(self)

def guardar_usuario(self):
    with open("usuarios.txt", "a") as archivo:
        archivo.write(f"{self.nombre},{self.contrasenia},{self.Grado},{self.especialidad},{self.estado}\n")

def cargar_usuarios():
    usuarios = []
    try:
        with open("usuarios.txt", "r") as archivo:
            for linea in archivo:
                nombre, contrasenia, Grado, especialidad, estado = linea.strip().split(",")
                usuario = Usuario(nombre, contrasenia, Grado, especialidad, estado)
                usuarios.append(usuario)
    except FileNotFoundError:
        pass
    return usuarios

def leerSignos(int num):
    k = Archivo.read()
    result = ""
    lista = k.split()
    try:
        with open("Guardados.txt","r") as archivo:
            result = lista[num]
    return result

def ofucarContraseña(Ncontra):
    for i in range(len(Ncontra)):
        m = leerSignos(i)
        Ncontra[i] = "*"

def leerUsuarios():
    usuarios = []
    try:
        with open("usuarios.txt", "r") as archivo:
            for linea in archivo:
                nombre, contrasenia, Grado, especialidad, estado = linea.strip().split(",")
                usuario = Usuario(nombre, contrasenia, Grado, especialidad, estado)
                usuarios.append(usuario)
    except FileNotFoundError:
        pass
    return usuarios