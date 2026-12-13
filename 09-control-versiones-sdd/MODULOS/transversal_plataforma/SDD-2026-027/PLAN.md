# Plan — `SDD-2026-027`

## Enfoque

1. Inventariar las tablas de `public` sin `tenant_id`, su tabla padre y sus consumidores (backend principal y servicio M8 del Squad 3).
2. Comprobar en Supabase que no hay filas huérfanas ni hijos con un padre de otra institución, y qué padres tienen `UNIQUE (tenant_id, id)`.
3. Escribir la migración `20261122000300_s1_tenant_rls_tablas_heredadas.sql`. En cada tabla:
   - columna nueva, rellenada desde el padre;
   - `NOT NULL` y `DEFAULT`;
   - FK, índices y RLS;
   - FK compuestas (C-04).

   Además, `noticias` recibe `UNIQUE (tenant_id, id)`.
4. Probar y aplicar:
   - en PGlite, todas las migraciones desde cero y sobre una base con datos;
   - en Supabase, con su fila en `pgmigrations`;
   - verificar con `sms_runtime`.
5. `requirePermission('reports:read')` en las 6 lecturas analíticas.
6. RF-48: endpoint diario y cuadrícula en la vista existente de mapas de calor (modo API y simulación).
7. Analizar RF-32 a RF-35 contra las fichas, el esquema y los contratos; implementar solo si no hay que inventar reglas.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Un INSERT del backend sin contexto de institución fallaría | Todas las consultas a esas tablas corren dentro de `withTenant` (verificado con `grep`), y el `DEFAULT app_tenant_id()` llena la columna |
| El servicio M8 del Squad 3 (`backend/squad_3_calificaciones`) | Solo usa el esquema `squad3`; no toca estas tablas |
| Un rol sin `reports:read` usaba la analítica | Coincide con el menú; los actores de los RF no incluyen estudiantes ni apoderados |
| Los tramos intermedios de color de RF-48 | La ficha fija solo los extremos (100 % verde oscuro, < 70 % rojo); los tramos están en `DAILY_ATTENDANCE_SCALE` y se pueden ajustar |

## Reversión segura

- **Código:** `git revert` del commit.
- **BD:** la migración solo agrega. Para revertirla, escribir una migración nueva (nunca editar la aplicada) que, en las 8 tablas:
  - borre las políticas y desactive la RLS;
  - borre las FK, los índices y las restricciones nuevas;
  - borre la columna `tenant_id`.
