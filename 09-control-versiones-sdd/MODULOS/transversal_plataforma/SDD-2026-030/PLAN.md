# Plan — `SDD-2026-030`

## Estrategia

Retiro por capas, compilando después de cada squad:

1. Squad 1 (sesión, login, administración, auditoría, autoservicio).
2. Squad 2 (matrícula, aula, kiosco, carnés, practicantes, jornada docente).
3. Portal público e intranet.
4. Squads 4 y 5 (fuentes de datos y hooks).
5. Squad 3 (planilla, conclusiones, actividades, rectificaciones).
6. Limpieza de importaciones, comentarios y tipos (`DataSourceMode`, `*SimulatorMode`).

Antes de borrar un mock se revisó si contenía valores reales de la institución o del CNEB; esos valores pasaron a `constants/`.

## Dependencias

- Ninguna de backend ni de BD. Las rutas `/api/v1` que ya consumía el modo real no cambian.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Perder datos reales escondidos en los mocks | Revisión de cada mock; valores reales movidos a `constants/` |
| Pantallas que solo funcionaban en simulación quedan vacías | Aviso explícito "aún no disponible" con el RF pendiente |
| Romper tipos compartidos | `tsc --noEmit` tras cada squad y `build` completo |
| Sin cuentas de QA para demostrar en local | Usar cuentas reales de la BD de pruebas (ver `SDD-2026-028`) |

## Reversión

`git revert` del commit que registre este cambio. No hay migraciones ni cambios de backend.
