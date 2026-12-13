# Pruebas — `SDD-2026-028`

Resultados observados el 2026-11-23 en la rama `sebas` (base `59f5149a`, sin commit), contra la BD de pruebas en Supabase.

## Ejecuciones de la prueba E2E

1. **Primera ejecución:** 6 de 7. La de RF-48 falló por el dato de prueba elegido (18/11 no tenía asistencia en el rango). Se corrigió la prueba para usar el primer día con datos.
2. **Segunda ejecución** (solo login, RF-48 y logout): 3 de 3.
3. **Ejecución completa tras corregir el login:** 7 de 7 en 52 s.

## Resultado por prueba

| Prueba | Resultado |
|---|---|
| RF-01: login real con 2 usuarios temporales; clave incorrecta → 401 | OK |
| RBAC: 3 lecturas analíticas → 403 para SECRETARIA, 200 para SUPERADMIN | OK |
| RF-10 → RF-48: alta de día no lectivo; el mapa diario pasa de 28 a 1 celda (el día con 27 celdas desaparece) | OK |
| RF-36/38/46: evaluación nueva; lote con 15 y "B"; segunda versión 18 → "AD"; lote con versión vieja → `OPTIMISTIC_LOCK_CONFLICT` y la BD conserva 18 | OK |
| RF-25/22: registro por `sync-batch`, relectura, justificación y relectura (`TARDANZA_JUSTIFICADA`, `justificada = true`) | OK |
| RF-69: comunicado sin publicar creado y leído | OK |
| RF-02: tras `logout`, el mismo token → 401 | OK |

## Login antes y después de la corrección

| Caso | Antes | Después |
|---|---|---|
| Clave correcta | 6,5 s | 1,35 s |
| Clave incorrecta | 80,6 s | 0,93 s |

`EXPLAIN` del original: `crypt()` en el filtro del *seq scan* de `usuarios`, antes del filtro por identificador.

## Limpieza

Línea base antes de la primera ejecución, igual después de la limpieza:
- usuarios 1015, personas 1015, usuario_roles 1016, sesiones 33;
- días no lectivos 0, evaluaciones 1, calificaciones 10;
- asistencias 1012, avisos 0, comunicados 0, notificaciones 0.

No queda ningún usuario `e2e_*`. La bitácora de auditoría pasó de 43 a 78 entradas: el rastro inmutable aceptado.

## Otras verificaciones

| Prueba | Comando | Resultado |
|---|---|---|
| Build y pruebas backend | `npm run build`, `npm test` | OK; 16 de 16 |

## No ejecutado

- La prueba con un Redis real: se usó el servidor RESP mínimo de la prueba.
- Los RF "Hecho" fuera de la lista anterior.
