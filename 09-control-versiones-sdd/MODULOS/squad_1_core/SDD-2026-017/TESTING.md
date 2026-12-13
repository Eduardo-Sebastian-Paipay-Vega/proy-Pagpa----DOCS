# Pruebas — `SDD-2026-017`

Resultados observados el 2026-11-22 en la rama `sebas` (base `35002cf1`, sin commit).

| Prueba | Resultado |
|---|---|
| `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `npm run build` (frontend) | OK |
| Navegador 1280 px, SUPERADMIN (sesión simulada QA), `/intranet/calificaciones/planilla` | Grupo *Calificaciones* abierto al cargar, «Planilla Modo Excel» activo, badge de avisos `2`, pie fijo visible |
| `Ctrl+B` | Alterna 260 ↔ 68 px; cookie `sidebar_collapsed` escrita |
| Flyout colapsado | Lista los 5 sub-ítems; elegir «Conclusiones MINEDU» navega a `/intranet/calificaciones/conclusiones` |
| Rol PORTERIA | Solo *Inicio*, *Avisos* y *Asistencia* (Resumen, Kiosco de portería); las demás secciones se ocultan; la ruta de calificaciones muestra 403 |
| 390 px | El drawer abre con el menú; elegir *Inicio* lo cierra y navega a `/intranet` |
| Consola del navegador | Sin errores de hidratación; solo 401/403 de API por usar tokens simulados contra el backend local |

**No verificado:** recarga con F5 manteniendo grupo y ancho, porque la sesión simulada vive en memoria y se pierde al recargar; el estado inicial se lee de la cookie en el servidor (revisado en código y build). Tampoco se probó con una sesión real del backend. El auditor de PrimeReact no aplica: el cambio no usa PrimeReact.

## Ajuste posterior (2026-11-22): sin barra de scroll en el sidebar

- El cuerpo del menú se desplaza sin barra visible (clase `.sidebar-scroll` en `frontend/app/globals.css`, igual que la página) y muestra un desvanecido de 24/32 px arriba o abajo solo cuando hay más ítems en esa dirección; el ítem activo se lleva a la vista al navegar.
- Verificado en navegador a 1280×800 con SUPERADMIN: sin barra, desvanecido inferior al cargar y superior al desplazar. `npm run lint` (0 errores) y `npm run build` OK.
