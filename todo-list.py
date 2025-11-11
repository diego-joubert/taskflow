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


def modificar_tarea(tarea, nuevo_nombre="", cambiar_estado=False):
    """Modifica una tarea. Esto es, cambia su nombre o su estado (ya sea marcarla como completada o dejarla pendiente).

    Args:
        tarea (Tarea): La tarea a modificar
        nuevo_nombre (str, optional): Nuevo nombre que tendra la tarea. Defaults to ''.
        cambiar_estado (bool, optional): Decidir si cambiar o no el estado (marcar o desmarcar). Defaults to False.
    """

    if cambiar_estado:
        tarea.estado = "completado" if tarea.estado == "pendiente" else "pendiente"

    # Renombrar si se especifica un nombre diferente
    if nuevo_nombre and nuevo_nombre != tarea.nombre:
        tarea.nombre = nuevo_nombre


def eliminar_tarea(lista, tarea):
    """Elimina una tarea de la lista

    Args:
        lista (list): Lista de tareas
        tarea (Tarea): Tarea a eliminar
    """

    if len(lista) == 0:
        print(
            "La lista esta vacia. Asegurese de añadir al menos una tarea antes de eliminar nada."
        )
        return

    lista.remove(tarea)


tareas = []
agregar_tarea(tareas, "Hacer algo")
agregar_tarea(tareas, "Hacer algo mas")
ver_tareas(tareas)

# Marcar como completada
modificar_tarea(tareas[0], cambiar_estado=True)
ver_tareas(tareas)

# Cambiar nombre
modificar_tarea(tareas[1], "Hacer algo diferente")
ver_tareas(tareas)

agregar_tarea(tareas, "Algo nuevo para hacer")

# Eliminamos la primera tarea
eliminar_tarea(tareas, tareas[0])

ver_tareas(tareas)
