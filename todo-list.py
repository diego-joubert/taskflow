class Tarea:
    """Clase de datos para las tareas"""

    def __init__(self, nombre):
        self.nombre = nombre
        self.estado = "pendiente"


def agregar_tarea(lista, nombre_tarea):
    """Agrega una tarea a la lista

    Args:
        lista (list): Lista de tareas
        nombre_tarea (str): Nombre de la tarea a añadir
    """

    # Comprobar si la tarea no ha sido añadida
    for tarea in lista:
        if tarea.nombre == nombre_tarea:
            return

    lista.append(Tarea(nombre_tarea))


def ver_tareas(lista):
    """Renderiza y muestra las tareas en un formato legible

    Args:
        lista (list): Lista de tareas
    """

    if len(lista) == 0:
        print("La lista esta vacia. No hay tareas para mostrar.")
        return

    print("Tareas".center(100, "-"))
    print("Nombre".center(47) + "  |" + "Estado".center(47))
    print("-" * 100)

    for tarea in lista:
        print(tarea.nombre.center(47) + "  |" + tarea.estado.center(47))


tareas = []
agregar_tarea(tareas, "Hacer algo")
agregar_tarea(tareas, "Hacer algo mas")
ver_tareas(tareas)
