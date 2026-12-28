from 

bucle=""

def iniciar_sesion():
    while bucle != "exit":
        usuario = input("Ingrese su nombre de usuario: ")
        contrasena = input("Ingrese su contraseña: ")

        # Aquí puedes agregar la lógica para verificar el usuario y la contraseña
        if verificar_credenciales(usuario, contrasena):
            print("Inicio de sesión exitoso.")
            bucle ="exit"
        else:
            print("Usuario o contraseña incorrectos. Intente nuevamente.")

def ofucarContraseña(Ncontra):
    for i in range(len(Ncontra)):
        m = leerSignos(i)
        Ncontra[i] = "*"

def leerSignos(int num):
    k = Archivo.read()
    result = ""
    lista = k.split()
    try:
        with open("Guardados.txt","r") as archivo:
            result = lista[num]
    return result

def verificar_credenciales(usuario, contrasena):

    if usuario == "admin" and contrasena == "1234":
        return True
    else:
        return False