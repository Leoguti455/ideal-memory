"""
Librería CRUD básica para manejar una lista de datos.
"""

# Lista global para almacenar datos (en un caso real, usa una base de datos)
datos = []

def crear():
    """
    Crea un nuevo elemento en la lista.
    """
    nombre = input("Ingresa un nombre: ")
    datos.append(nombre)
    print(f"Elemento '{nombre}' agregado. Lista actual: {datos}")
    return datos

def leer():
    """
    Lee y muestra todos los elementos en la lista.
    """
    print("Datos hasta ahora:", datos)
    return datos

def actualizar():
    """
    Actualiza un elemento existente en la lista.
    """
    if not datos:
        print("No hay datos para actualizar.")
        return datos
    
    print("Lista actual:", datos)
    try:
        indice = int(input("Ingresa el índice del elemento a cambiar (empezando desde 0): "))
        if 0 <= indice < len(datos):
            nuevo_valor = input("Ingresa el nuevo valor: ")
            datos[indice] = nuevo_valor
            print(f"Elemento en índice {indice} actualizado a '{nuevo_valor}'. Lista actual: {datos}")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Por favor, ingresa un número válido.")
    return datos

def eliminar():
    """
    Elimina un elemento de la lista.
    """
    if not datos:
        print("No hay datos para eliminar.")
        return datos
    
    print("Lista actual:", datos)
    try:
        indice = int(input("Ingresa el índice del elemento a eliminar (empezando desde 0): "))
        if 0 <= indice < len(datos):
            eliminado = datos.pop(indice)
            print(f"Elemento '{eliminado}' eliminado. Lista actual: {datos}")
        else:
            print("Índice inválido.")
    except ValueError:
        print("Por favor, ingresa un número válido.")
    return datos

def menu():
    """
    Menú interactivo para usar las funciones CRUD.
    """
