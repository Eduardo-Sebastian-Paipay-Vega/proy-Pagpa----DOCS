# Pruebas — `SDD-2026-023`

Resultados observados el 2026-11-22 en la rama `sebas` (base `f9f7d89b`, sin commit).

| Prueba | Comando / método | Resultado |
|---|---|---|
| Tipos | `npx tsc --noEmit -p .` (frontend) | OK, sin errores |
| Lint | `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| Build | `npm run build` (frontend) | OK |
| PrimeReact Guardian | `audit_primereact.py frontend` | 0 errores, 0 avisos |
| Scanner | `scan-mocks.mjs .` | 84 hallazgos (sin cambio). En el alcance solo quedan los archivos `mocks/` y las latencias dentro de las ramas de simulación |
| Chaos Test | Backend apagado (proxy `/api/v1` → `127.0.0.1:3001` sin servicio), `next dev` | `/` (cartelera): "No se pudieron cargar los comunicados", 0 comunicados. `/noticias`: "No se pudieron cargar las noticias", 0 artículos. `/noticias/cualquier-slug`: "No se pudo cargar la noticia". `/contacto`: 0 eventos, "El calendario cívico aún no está publicado", enlace a la Mesa de partes y ningún número de expediente. `/tramites/consulta`: campo vacío, sin atajos; con `?codigo=…` el `GET /public/mesa-partes/track/…` responde 500 y se muestra "No se pudo consultar el expediente", sin expedientes de ejemplo. `/verificar` y `/kiosco`: sin atajos de ejemplo |

## Nota del entorno

Un servidor `next dev` previo seguía escuchando en el puerto 3000; la prueba se hizo sobre él. Cuando una instancia de desarrollo ocupa el 3001 (puerto del backend), el proxy se llama a sí mismo y las peticiones quedan pendientes: es un efecto del entorno local, no del código.

## No ejecutado

- Registro real de un trámite y su seguimiento, y escenarios con backend disponible: no hay BD aislada; la de `backend/.env` es compartida.
