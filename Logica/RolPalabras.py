import Usuarios.Usuario as Usuario

# esquema debe de ser los ultimos chats y quien mando

diccionario = {[],[]}

def recordar():
    with open("Memoria/frases.txt", "r", encoding="utf-8") as archivo:
        for linea in archivo:
            if "|" not in linea:
                continue
            pregunta, respuesta = linea.strip().split("|")
            diccionario[0][0].append(pregunta)
            diccionario[1][0].append(respuesta)
    return diccionario

def responder():
    leer()
    buscarRespuesta()

def guardar():
    with open("Memoria/frases.txt", "a", encoding="utf-8") as archivo:
        archivo.write(f"{Usuario.entrada}|{Usuario.respuesta}\n")


def leer():
    input = Usuario.entrada
    diccionario[0][0].append(input)

def buscarRespuesta():
    with open("Memoria/frases.txt", "r", encoding="utf-8") as Respuestas:
        for linea in Respuestas:
            if "|" not in linea:
                continue
            pregunta, respuesta = linea.strip().split("|")
            if pregunta == Usuario.entrada:
                diccionario[1][0].append(respuesta)
                return respuesta
            else:
                diccionario[1][0].append("No se encontró una respuesta para esa pregunta.")
                return "No se encontró una respuesta para esa pregunta."
    return None