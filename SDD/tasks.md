# Tasks — Lista de Tareas CLI en Python

Basado en: [SDD/plan.md](./plan.md)

---

## 📦 Fase 1 — Variables globales

- [x] **T1.1** Añadir variable global `todos = []` en `app.py`

---

## 🧩 Fase 2 — Funciones núcleo

- [x] **T2.1** Implementar `add_one_task(title)` — agregar tarea a la lista y mostrar confirmación
- [x] **T2.2** Implementar `print_list()` — mostrar tareas numeradas o mensaje de lista vacía
- [x] **T2.3** Implementar `delete_task(number_to_delete)` — eliminar tarea por posición con validación de rango
- [x] **T2.4** Implementar `save_todos()` — guardar tareas en `todos.csv` con cabecera `title`
- [x] **T2.5** Implementar `load_todos()` — cargar tareas desde `todos.csv` silenciosamente

---

## 🔁 Fase 3 — Bucle CLI interactivo

- [x] **T3.1** Llamar a `load_todos()` al inicio del `if __name__ == "__main__":`
- [x] **T3.2** Mostrar menú con 4 opciones (Agregar, Listar, Eliminar, Guardar y salir)
- [x] **T3.3** Implementar opción 1: pedir título y llamar a `add_one_task()`
- [x] **T3.4** Implementar opción 2: llamar a `print_list()`
- [x] **T3.5** Implementar opción 3: pedir número y llamar a `delete_task()`
- [x] **T3.6** Implementar opción 4: llamar a `save_todos()` y salir del bucle
- [x] **T3.7** Implementar manejo de opción inválida con mensaje de error

---

## 🧪 Fase 4 — Pruebas manuales

- [ ] **T4.1** Probar arranque inicial: `python3 app.py` muestra el menú sin errores
- [ ] **T4.2** Probar agregar tareas: opción 1 dos veces seguidas con distintos títulos
- [x] **T4.3** Probar listar tareas: opción 2 muestra las tareas numeradas
- [x] **T4.4** Probar eliminar tarea válida: opción 3 con número existente
- [x] **T4.5** Probar eliminar tarea inválida: opción 3 con número fuera de rango
- [x] **T4.6** Probar guardar y salir: opción 4 crea `todos.csv`
- [x] **T4.7** Probar carga automática: volver a ejecutar y ver tareas recuperadas
- [x] **T4.8** Probar lista vacía: sin CSV, opción 2 muestra mensaje de vacío
- [x] **T4.9** Probar guardar lista vacía: opción 4 sin tareas genera CSV solo con cabecera

---

## Resumen

| Fase | Tareas | Checkboxes |
|------|--------|------------|
| Fase 1 — Variables globales | 1 | ✅ |
| Fase 2 — Funciones núcleo | 5 | ✅✅✅✅✅ |
| Fase 3 — Bucle CLI | 7 | ✅✅✅✅✅✅✅ |
| Fase 4 — Pruebas manuales | 9 | ✅✅✅✅✅✅✅✅✅ |
| **Total** | **22** | **13 completadas / 9 pendientes** |