# SDD — Software Design Document

## Lista de Tareas CLI en Python

---

## 1. Resumen del proyecto

Aplicación de terminal para gestionar una lista de tareas (to-do list). Desarrollada para el equipo de operaciones de una empresa de logística. Permite crear, listar, eliminar, guardar y cargar tareas desde la línea de comandos usando solo la librería estándar de Python.

## 2. Requisitos funcionales

| # | Función | Descripción |
|---|---------|-------------|
| 1 | `add_one_task(title)` | Agrega una nueva tarea a la lista en memoria |
| 2 | `print_list()` | Muestra todas las tareas pendientes con su posición numérica |
| 3 | `delete_task(number_to_delete)` | Elimina una tarea por su posición en la lista |
| 4 | `save_todos()` | Persiste las tareas en un archivo `todos.csv` |
| 5 | `load_todos()` | Carga las tareas desde `todos.csv` hacia memoria |
| 6 | CLI interactivo | Bucle que permite al usuario usar todas las funciones anteriores |

## 3. Decisiones de diseño

### 3.1 Formato del archivo CSV

- **Archivo**: `todos.csv`
- **Formato**: CSV con cabecera (`title`) para que sea reutilizable y legible
- **Contenido esperado**:
  ```csv
  title
  Comprar material de oficina
  Revisar inventario del almacén
  ```

### 3.2 Lista en memoria

- Variable global `todos = []` de tipo `list[str]`
- Cada tarea es un string (el título)
- Se inicializa vacía y se puebla llamando a `load_todos()` al arrancar

### 3.3 Manejo de errores

- Mensajes amigables para el usuario (no errores crudos del sistema)
- Si se intenta eliminar una posición que no existe → mensaje: *"No existe esa tarea"*
- Si el archivo CSV no existe al cargar → se ignora silenciosamente (lista vacía)
- Si el archivo CSV está vacío o corrupto → lista vacía, sin errores

### 3.4 Carga automática al inicio

- `load_todos()` se invoca automáticamente al arrancar la aplicación
- El usuario recupera sus tareas de la sesión anterior sin intervención manual

### 3.5 Referencia visual

- **Descartada**. No hay que imitar ninguna imagen o diseño visual previo.
- El formato del menú y la salida se definen libremente durante la implementación.

### 3.6 Restricciones técnicas

- **Solo librería estándar de Python**: `csv`, `os`
- **No** usar paquetes externos como `rich`, `click`, `colorama`, etc.
- Edición de tareas (actualización en sitio) queda **fuera del alcance**

## 4. Arquitectura

### 4.1 Archivos del proyecto

| Archivo | Propósito |
|---------|-----------|
| `app.py` | Archivo principal con toda la lógica |
| `todos.csv` | Archivo de persistencia (se genera automáticamente) |
| `SDD/specs.md` | Este documento de diseño |

### 4.2 Estructura del código (`app.py`)

```
imports (csv, os)
constantes (TASKS_FILE = "todos.csv")
variable global (todos = [])

Función add_one_task(title)
Función print_list()
Función delete_task(number_to_delete)
Función save_todos()
Función load_todos()

if __name__ == "__main__":
    load_todos()  # carga automática
    Bucle CLI:
        - Mostrar menú de opciones
        - Leer input del usuario
        - Ejecutar acción según opción
```

## 5. Criterios de evaluación

- [x] `add_one_task(title)` agrega correctamente nuevas tareas a la lista activa
- [x] `print_list()` muestra las tareas en orden con posiciones referenciables
- [x] `delete_task(number_to_delete)` elimina la tarea correcta y actualiza la lista
- [x] `save_todos()` guarda las tareas actuales en `todos.csv` con formato reutilizable
- [x] `load_todos()` reconstruye correctamente las tareas desde `todos.csv`
- [x] El flujo CLI es consistente: crear, listar, eliminar, guardar y cargar

## 6. Estado del proyecto

| Etapa | Estado |
|-------|--------|
| Análisis de requisitos | ✅ Completado |
| Decisiones de diseño | ✅ Completado |
| Documentación (SDD/specs.md) | ✅ Completado |
| Implementación de funciones | ⬜ Pendiente |
| Implementación del CLI | ⬜ Pendiente |
| Pruebas manuales | ⬜ Pendiente |