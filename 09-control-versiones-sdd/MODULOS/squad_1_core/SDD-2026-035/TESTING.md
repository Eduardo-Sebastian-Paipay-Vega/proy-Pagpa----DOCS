# Pruebas — `SDD-2026-035`

Resultados observados el 2026-11-23 en la rama `sebas`, sin commit.

| Prueba | Resultado |
|---|---|
| `npx tsc --noEmit` | Sin errores |
| `eslint SessionProvider.tsx` | Sin errores |
| Web Locks en el navegador del panel (dos peticiones al mismo lock) | Disponible; la segunda empieza cuando termina la primera (A 17–330 ms, B 331–632 ms) |
| Antes del canal compartido: dos pestañas, recarga simultánea (2.ª ronda) | Falló: `REFRESH_REUSE` a las 16:18:48 UTC y ambas pestañas en `/login` |
| Una pestaña, renovaciones al cargar y en 20 s de reposo (con `retryAfter401`) | 1 al cargar, 0 en reposo |
| Dos pestañas, recarga simultánea, 3 rondas (16:25 UTC) | Ambas con sesión en las 3; 1.ª ronda: una renovó y la otra tomó la sesión compartida; 2.ª y 3.ª: una renovación por pestaña, en turno |
| Dos pestañas, 30 s de reposo tras las recargas | 0 renovaciones |
| Rotación forzada (refresh directo) con el WebSocket anterior | La otra pestaña renovó 59 s después sin ningún 401 (cierre del WebSocket por el chequeo de 60 s) |
| Rotación forzada con el WebSocket corregido, 2,5 min de observación | 1 renovación necesaria 53 s después; ninguna más |
| `logs_auditoria` entre 16:24 y 16:34 UTC | Solo 2 `LOGIN`; ningún `REFRESH_REUSE` |
