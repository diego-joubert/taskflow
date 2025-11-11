class Tarea:
    """Clase de datos para las tareas"""

    def __init__(self, nombre):
        self.nombre = nombre
        self.estado = "pendiente"

    def __str__(self):
        return f"{self.nombre}"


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


tareas = []
agregar_tarea(tareas, "Hacer algo")
agregar_tarea(tareas, "Hacer algo mas")
print(tareas)
