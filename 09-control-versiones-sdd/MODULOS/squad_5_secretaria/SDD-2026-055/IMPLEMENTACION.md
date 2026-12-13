# Registro de Implementación — `SDD-2026-055`

## 1. Archivos afectados

| Archivo | Cambio |
|---|---|
| `frontend/app/(landing)/page.tsx` | `<div className="bbd-page bg-transparent">` → `<div>`, con un comentario que explica por qué no lleva `.bbd-page`. |

## 2. Decisiones

- **Quitar la clase en vez de forzar `!bg-transparent`:** el `.bbd-page` del contenedor era redundante, porque el layout ya lo aplica, y era la causa del fondo opaco.
- **No tocar `globals.css`:** la regla `.bbd-page` también pinta el fondo del layout público y la usan otras vistas.

## 3. Referencias Git

- **Origen del fallo:** `3170092c` (`SDD-2026-045`).
- **Base:** `3170092c` (`dev`).
- **Reversión:** `git revert <commit>`.
