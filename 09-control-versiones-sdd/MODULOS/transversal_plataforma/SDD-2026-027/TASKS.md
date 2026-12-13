# Tareas — `SDD-2026-027`

- [x] Inventario de tablas sin `tenant_id`, padres y consumidores.
- [x] Comprobación de huérfanos y mezclas de institución en Supabase (0).
- [x] Migración `20261122000300` y 2 pruebas nuevas en `database/tests`.
- [x] Aplicación en Supabase y verificación con `sms_runtime` (lectura y escritura con `ROLLBACK`).
- [x] `reports:read` en las 6 lecturas analíticas.
- [x] RF-48: `GET /analytics/attendance/daily-heatmap` y cuadrícula diaria.
- [x] Análisis de RF-32 a RF-35: bloqueados por falta de modelo y contrato (ver `SPEC.md`).
- [x] Matriz RF y `database/README.md` actualizados.
- [ ] Probar el 403 de `reports:read` y el endpoint por HTTP con una sesión real (requiere el backend con credenciales).
- [ ] Decidir con el Squad 2 el modelo de horario, contrato y reprogramación (RF-32 a RF-35).
- [ ] Decidir con el Squad 4 si `metricas_impacto_ssu` lleva `tenant_id`.
- [ ] Commit (solo con confirmación del líder).
