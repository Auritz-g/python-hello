# Plan de Implementación

## Lista de Tareas CLI en Python

Basado en: [SDD/specs.md](./specs.md)

---

## Fase 1: Variables globales y constantes

| Elemento | Archivo | Estado |
|----------|---------|--------|
| `import csv` | `app.py` | ✅ Listo |
| `import os` | `app.py` | ✅ Listo |
| `TASKS_FILE = "todos.csv"` | `app.py` | ✅ Listo |
| `todos = []` (lista global) | `app.py` | ⬜ Pendiente |

---

## Fase 2: Implementar funciones núcleo

### Paso 2.1 — `add_one_task(title)`

- [ ] Recibe un string `title`
- [ ] Agrega `title` a la lista global `todos`
- [ ] Muestra mensaje de confirmación: `"✅ Tarea '{title}' agregada."`
- **Archivo:** `app.py`

### Paso 2.2 — `print_list()`

- [ ] Si `todos` está vacío → muestra: `"📭 No hay tareas pendientes."`
- [ ] Si hay tareas → recorre con `enumerate` (empezando en 1):
      ```
      1. Comprar material de oficina
      2. Revisar inventario del almacén
      ```
- **Archivo:** `app.py`

### Paso 2.3 — `delete_task(number_to_delete)`

- [ ] Valida que `number_to_delete` esté en rango válido (1 a len(todos))
- [ ] Si válido → `todos.pop(number_to_delete - 1)` y mensaje: `"🗑️ Tarea eliminada."`
- [ ] Si inválido → mensaje: `"❌ No existe esa tarea."`
- **Archivo:** `app.py`

### Paso 2.4 — `save_todos()`

- [ ] Abre `todos.csv` en modo write con `newline=""`
- [ ] Crea `csv.writer`
- [ ] Escribe cabecera: `["title"]`
- [ ] Escribe una fila por cada tarea en `todos`
- [ ] Muestra mensaje: `"💾 Tareas guardadas en todos.csv"`
- **Archivo:** `app.py`

### Paso 2.5 — `load_todos()`

- [ ] Si `todos.csv` no existe → `return` (silencioso)
- [ ] Si existe → abre con `csv.DictReader`
- [ ] Lee cada fila y extrae `row["title"]` → lo agrega a `todos`
- [ ] Silencioso (sin mensajes al usuario)
- **Archivo:** `app.py`

---

## Fase 3: Bucle CLI interactivo

| Elemento | Detalle |
|----------|---------|
| **Carga inicial** | Antes del bucle: `load_todos()` |
| **Menú** | Mostrar opciones numeradas |
| **Opciones** | 1. Agregar tarea |
| | 2. Listar tareas |
| | 3. Eliminar tarea |
| | 4. Guardar y salir |

### Comportamiento esperado:

```
=== LISTA DE TAREAS CLI ===
1. Agregar tarea
2. Listar tareas
3. Eliminar tarea
4. Guardar y salir

Selecciona una opción: 1
Título de la tarea: Comprar material
✅ Tarea 'Comprar material' agregada.

Selecciona una opción: 2
1. Comprar material

Selecciona una opción: 4
💾 Tareas guardadas en todos.csv
```

### Manejo de opciones:

- **Opción 1:** Pide título por `input()` → llama `add_one_task(title)`
- **Opción 2:** Llama `print_list()`
- **Opción 3:** Pide número por `input()` → llama `delete_task(int(n))`
- **Opción 4:** Llama `save_todos()` → `break` (sale del bucle)
- **Opción inválida:** Muestra `"❌ Opción inválida. Intenta de nuevo."`

---

## Fase 4: Pruebas manuales

| # | Escenario | Pasos | Resultado esperado |
|---|-----------|-------|--------------------|
| 1 | Arranque inicial | `python3 app.py` | Menú visible, sin errores |
| 2 | Agregar tareas | Opción 1 → "Comprar leche" → Opción 1 → "Llamar cliente" | Confirmación cada vez |
| 3 | Listar tareas | Opción 2 | `1. Comprar leche` / `2. Llamar cliente` |
| 4 | Eliminar tarea | Opción 3 → "1" | "Tarea eliminada", lista actualizada |
| 5 | Eliminar posición inválida | Opción 3 → "99" | "❌ No existe esa tarea." |
| 6 | Guardar y salir | Opción 4 | Se crea `todos.csv` |
| 7 | Carga automática | Volver a ejecutar `python3 app.py` | Tareas cargadas desde `todos.csv` |
| 8 | Lista vacía | Borrar CSV, ejecutar, Opción 2 | "📭 No hay tareas pendientes." |
| 9 | Guardar lista vacía | Opción 4 sin tareas | `todos.csv` solo con cabecera |

---

## Cronograma estimado

| Fase | Tareas | Esfuerzo |
|------|--------|----------|
| Fase 1 | Añadir variable global `todos` | ~1 min |
| Fase 2 | 5 funciones (add, print, delete, save, load) | ~15 min |
| Fase 3 | Bucle CLI interactivo | ~10 min |
| Fase 4 | Pruebas manuales (9 escenarios) | ~10 min |
| **Total** | **Todo el proyecto** | **~35 min** |

---

## Checklist de finalización

- [ ] Fase 1: variable global `todos`
- [ ] Paso 2.1: `add_one_task(title)`
- [ ] Paso 2.2: `print_list()`
- [ ] Paso 2.3: `delete_task(number_to_delete)`
- [ ] Paso 2.4: `save_todos()`
- [ ] Paso 2.5: `load_todos()`
- [ ] Fase 3: Bucle CLI completo
- [ ] Fase 4: Pruebas manuales pasadas