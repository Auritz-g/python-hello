# Lista de tareas CLI en Python
# 4Geeks Academy - Proyecto de herramientas internas

import csv
import os

TASKS_FILE = "todos.csv"
todos = []  # lista global de tareas en memoria


def add_one_task(title):
    """Agrega una nueva tarea a la lista en memoria."""
    todos.append(title)
    print(f"✅ Tarea '{title}' agregada.")


def print_list():
    """Muestra todas las tareas con posiciones numéricas."""
    if not todos:
        print("📭 No hay tareas pendientes.")
        return
    for i, task in enumerate(todos, start=1):
        print(f"{i}. {task}")


def delete_task(number_to_delete):
    """Elimina una tarea por su posición en la lista."""
    if 1 <= number_to_delete <= len(todos):
        todos.pop(number_to_delete - 1)
        print("🗑️ Tarea eliminada.")
    else:
        print("❌ No existe esa tarea.")


def save_todos():
    """Guarda las tareas en un archivo todos.csv."""
    with open(TASKS_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["title"])
        for task in todos:
            writer.writerow([task])
    print("💾 Tareas guardadas en todos.csv")


def load_todos():
    """Carga las tareas desde el archivo todos.csv."""
    if not os.path.exists(TASKS_FILE):
        return
    with open(TASKS_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            todos.append(row["title"])


if __name__ == "__main__":
    load_todos()

    print("=== LISTA DE TAREAS CLI ===")

    while True:
        print()
        print("1. Agregar tarea")
        print("2. Listar tareas")
        print("3. Eliminar tarea")
        print("4. Guardar y salir")
        print()

        option = input("Selecciona una opción: ")

        if option == "1":
            title = input("Título de la tarea: ")
            add_one_task(title)
        elif option == "2":
            print_list()
        elif option == "3":
            number = input("Número de la tarea a eliminar: ")
            delete_task(int(number))
        elif option == "4":
            save_todos()
            break
        else:
            print("❌ Opción inválida. Intenta de nuevo.")