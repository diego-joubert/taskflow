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
            print("La tarea ya existe.")
            return

    lista.append(Tarea(nombre_tarea))
    print("Tarea agregada con exito.")


def ver_tareas(lista, filtro="todas"):
    """Renderiza y muestra las tareas en un formato legible

    Args:
        lista (list): Lista de tareas
        filtro (str): Especifica un filtro para mostar las tareas
    """

    if len(lista) == 0:
        print("La lista esta vacia. No hay tareas para mostrar.")
        return

    if filtro == "todas":
        print("Tareas".center(100, "-"))
        print("Nombre".center(47) + "  |" + "Estado".center(47))
        print("-" * 100)

        for tarea in lista:
            print(tarea.nombre.center(47) + "  |" + tarea.estado.center(47))

    elif filtro == "pendientes":
        print("Tareas pendientes".center(100, "-"))
        print("Nombre".center(47))
        print("-" * 100)

        for tarea in lista:
            if tarea.estado == "pendiente":
                print(tarea.nombre.center(47))

    else:
        print("Tareas completadas".center(100, "-"))
        print("Nombre".center(47))
        print("-" * 100)

        for tarea in lista:
            if tarea.estado == "completado":
                print(tarea.nombre.center(47))


def modificar_tarea(tarea, nuevo_nombre="", cambiar_estado=False):
    """Modifica una tarea. Esto es, cambia su nombre o su estado (ya sea marcarla como completada o dejarla pendiente).

    Args:
        tarea (Tarea): La tarea a modificar
        nuevo_nombre (str, optional): Nuevo nombre que tendra la tarea. Defaults to ''.
        cambiar_estado (bool, optional): Decidir si cambiar o no el estado (marcar o desmarcar). Defaults to False.
    """

    if not tarea:
        return

    if cambiar_estado:
        tarea.estado = "completado" if tarea.estado == "pendiente" else "pendiente"
        print(f"Estado cambiado a {tarea.estado}")

    # Renombrar si se especifica un nombre diferente
    if nuevo_nombre and nuevo_nombre != tarea.nombre:
        tarea.nombre = nuevo_nombre
        print(f"Tarea renombrada. Nuevo nombre: {tarea.nombre}")


def eliminar_tarea(lista, tarea):
    """Elimina una tarea de la lista

    Args:
        lista (list): Lista de tareas
        tarea (Tarea): Tarea a eliminar
    """

    if not tarea:
        return

    if len(lista) == 0:
        print(
            "La lista esta vacia. Asegurese de añadir al menos una tarea antes de eliminar nada."
        )
        return

    if tarea not in lista:
        print("La tarea que desea eliminar no existe.")
        return

    lista.remove(tarea)
    print("Tarea eliminada satisfactoriamente.")


def find(lista, name):
    """Encuentra una tarea por su nombre y la devuelve

    Args:
        name (str): EL nombre de la tarea a buscar
    """

    if len(lista) == 0:
        print("La lista esta vacia.")
        return

    for tarea in lista:
        if tarea.nombre == name:
            return tarea

    print("No se ha podido encontrar la tarea")


tareas = []

# ------------- Interfaz de Usuario ------------------

print("Sistema de Gestion de Tareas v0.1".center(100))

while True:
    print("\n¿Que desea hacer?".center(100))
    print("1. Agregar una nueva tarea")
    print("2. Eliminar una tarea existente")
    print("3. Modificar una tarea")
    print("4. Ver las tareas")
    print("5. Filtrar tareas")
    print("6. Salir")

    try:
        opcion = int(input("\nElija una opcion: "))
    except ValueError:
        print("\nDebe ingresar un numero entero entre 1 y 6")

    match (opcion):
        case 1:
            nombre = input("Ingrese un nombre para la nueva tarea: ")
            agregar_tarea(tareas, nombre)
        case 2:
            nombre = input("¿Que tarea desea eliminar? Escriba el nombre: ")
            eliminar_tarea(tareas, find(tareas, nombre))
        case 3:
            nombre = input("Ingrese el nombre de la tarea a modificar: ")

            print("\n¿Que desea hacer?".center(100))
            print("1. Cambiar nombre")
            print("2. Marcar como completada")

            try:
                opc = int(input("\nElija una opcion: "))
            except ValueError:
                print("Solo puede escribir 1 o 2.")

            if opc == 1:
                nuevo_nombre = input("\nEscriba un nuevo nombre para la tarea: ")
                modificar_tarea(find(tareas, nombre), nuevo_nombre)
            else:
                modificar_tarea(find(tareas, nombre), cambiar_estado=True)

        case 4:
            ver_tareas(tareas)
        case 5:
            print("¿Que tipo de tareas desea filtrar?")
            print("1. Pendientes")
            print("2. Completadas")
            print("3. Todas")

            try:
                tipo_filtro = int(input("\nElija una opcion: "))
            except ValueError:
                print("Solo puede elegir entre 1, 2 y 3.")

            if tipo_filtro == 1:
                ver_tareas(tareas, filtro="pendientes")
            elif tipo_filtro == 2:
                ver_tareas(tareas, filtro="completadas")
            else:
                ver_tareas(tareas)
        case 6:
            break
        case _:
            print("\nDebe ingresar un numero entero entre 1 y 6.")
