# Base de datos

Migraciones versionadas y pruebas de PostgreSQL 16 del Sistema de Gestión Escolar.

Las reglas están en [ADR-004](../03-arquitectura-y-diseno/adr/adr-004-migraciones.md). El diseño está en el [modelo de datos canónico](modelo-datos-canonico.md), y el aislamiento por institución en [ADR-003](../03-arquitectura-y-diseno/adr/adr-003-aislamiento-rls.md).

## Estructura

```text
database/
├── init/          # 01_esquema_consolidado.sql: línea base histórica, NO se edita
├── migrations/    # migraciones SQL, en orden por marca de tiempo
│   └── contract/   # retirada de identidad legada, opt-in tras respaldo/backfill
└── tests/         # pruebas de restricciones, RLS y auditoría (PGlite)
```

## Comandos

```bash
npm install
```

Ejecutar las pruebas. No requieren servidor: PGlite es PostgreSQL compilado a WebAssembly.

```bash
npm test
```

Aplicar las migraciones pendientes a una base existente, por ejemplo la de `docker compose`:

```bash
DATABASE_URL="postgres://postgres:<clave>@localhost:5432/school_management" npm run migrate
```

La retirada de columnas legadas **no** se aplica con `npm run migrate`. Tras verificar respaldo, restauración y backfill, ejecutar primero `npm run verify:identity-contract` en `backend/` con `DATABASE_URL`, `ENCRYPTION_MASTER_KEY` y `DOCUMENT_HMAC_KEY`. Ese preflight comprueba que cada DNI legado se descifre y coincida con su HMAC. Después de verificar compatibilidad en el entorno autorizado, ejecutar la migración opt-in contra la base indicada por `DATABASE_URL`:

```bash
CORE_IDENTITY_CONTRACT_ACK=backup-restore-backfill-verified DATABASE_URL="postgres://..." npm run migrate:contract
```

El mismo historial `pgmigrations` registra el paso. La migración falla si algún DNI legado carece de documento cifrado y no usa `CASCADE`; una dependencia desconocida detiene la operación. En CI se prueba exclusivamente en `school_management_restore`, nunca en la base original ni en datos reales. Véase [el gate de Sprint 3](../08-ejecucion-sprints-y-auditorias/sprints-core/sprint-03-contract-gate.md).

Crear una migración nueva (genera el archivo con la marca de tiempo):

```bash
npm run migrate:create -- s2_asistencia_eventos_kiosco
```

## Migraciones actuales

| Archivo | Contenido |
|---|---|
| `20261022000000_baseline_consolidado.sql` | Copia exacta de `init/01_esquema_consolidado.sql` |
| `20261022000100_baseline_squad3.sql` | Copia exacta de `backend/squad_3_calificaciones/migrations/001_grades.sql` (M8) |
| `20261022010000_s1_contexto_y_roles.sql` | `app_tenant_id()`, `app_user_id()`, triggers comunes y el rol `sms_app` |
| `20261022010100_s1_nucleo_identidad.sql` | `personas` (DM-01, DM-02), usuario `sistema`, `usuarios`, `usuario_roles`, apoderados y consentimientos |
| `20261022010200_s1_nucleo_institucion_calendario.sql` | Configuración institucional, sedes, años, periodos, días no lectivos y escalas |
| `20261022010300_s2_nucleo_estructura_academica.sql` | Secciones por año, cursos, competencias, plan de estudios, carga lectiva y matrículas |
| `20261022010400_s1_nucleo_auditoria.sql` | `logs_auditoria` particionada por mes, con cadena de hash calculada en la base |
| `20261022010500_s1_rls_y_permisos.sql` | RLS en toda tabla con `tenant_id` y privilegios de `sms_app` |
| `20261023182000_s1_acceso_y_notificaciones.sql` | `sesiones_usuario` y `enlaces_acceso` (activación y recuperación de un uso) |
| `20261023190000_s1_rbac_y_cola.sql` | `permisos_core`, `rol_permisos_core` y cola de correo |
| `20261103000100_s5_correo_seguridad_obligatorio.sql` | Las notificaciones de seguridad no permiten desactivar el canal de correo (RF-76) |
| `20261103000200_s5_fuente_ficha_apoderados.sql` | `fichas_apoderados_verificados`: filiación verificada que acredita el parentesco (RF-15 → RF-75) |
| `20261103000300_s5_auditoria_historial_notas.sql` | Historial de notas en la cadena de auditoría (RF-66) |
| `20261103000400_s6_plano_control.sql` | Plano de control: `tenant_config_operativa`, `operaciones_tenant` y funciones `fn_operador_*` para `sms_operator` |
| `20261116224500_s7_login_silencioso_roles_dinamicos.sql` | Resolución silenciosa de institución en el login y roles dinámicos |
| `20261122000100_s2_s5_cierre_brechas.sql` | `asistencias_docentes` (RF-32–35), `tenant_id` + RLS en movimientos y adjuntos de expedientes (RF-86), `vm_asistencia_mensual` (RF-48) |
| `20261122000200_s1_cerrar_acceso_anonimo_supabase.sql` | Retira a los roles `anon` y `authenticated` de Supabase todo permiso en `public` (no hace nada fuera de Supabase) |
| `20261122000300_s1_tenant_rls_tablas_heredadas.sql` | `tenant_id` (relleno desde la tabla padre, `DEFAULT app_tenant_id()`), FK compuestas y RLS en `carnes_escolares`, `asistencias_alumnos`, `asistencias_practicantes`, `avisos_inasistencia`, `evaluaciones`, `calificaciones`, `conclusiones_descriptivas` y `noticias_galeria` |
| `20261123000100_s1_preferencias_usuario.sql` | `preferencias_usuario` (tema de la intranet por usuario, RLS limitada al propio usuario) — `SDD-2026-032` |
| `contract/20261102170000_s1_contract_identidad_usuarios.sql` | Fase *contract* opt-in (`npm run migrate:contract`) |

## Supabase (BD de pruebas)

- El backend se conecta con `pg` como `sms_runtime` (miembro de `sms_app`); **no se usa la API REST ni GraphQL de Supabase**. Por eso `anon` y `authenticated` no tienen permisos en `public`. No conceda permisos a esos roles: la clave `anon` es pública.
- Las migraciones aplicadas desde el panel o el conector de Supabase deben registrarse también en `pgmigrations` (misma transacción), para que `npm run migrate` no las repita.
- Todas las tablas de `public` con datos de una institución tienen `tenant_id` y RLS, salvo `banco_conclusiones_cneb` (catálogo normativo global) y `metricas_impacto_ssu` (su modelo lo define el Squad 4). Sin `app.tenant_id` el rol de la aplicación no ve filas.
- **Prueba E2E contra esta BD:** `npm run test:e2e:supabase` en `backend/`, con `E2E_TENANT_ID`, `E2E_CODIGO_MODULAR` y `E2E_MANIFEST` (archivo fuera del repositorio).
  - Crea 2 usuarios temporales y deja en `E2E_MANIFEST` los ids de todo lo que crea.
  - `sms_app` no tiene `DELETE` en esas tablas: se borran después con el rol dueño, en una transacción, en este orden:
    1. `calificaciones` y `evaluaciones`;
    2. `avisos_inasistencia` y `asistencias_alumnos`;
    3. `dias_no_lectivos` y `comunicados_cartelera`;
    4. `sesiones_usuario`, `usuario_roles`, `usuarios` y `personas`.
  - La bitácora de auditoría es inmutable: cada corrida deja allí su rastro (≈ 35 entradas).
- **Redis:** el backend lo necesita para cualquier sesión. Supabase no lo provee; el despliegue debe sumar uno (gestionado o propio).
- El proyecto contiene esquemas ajenos a este sistema (`booking`, `chat`, `geo`, `iam`, `identity_ctx`, `squad3`, …). No los usa ninguna migración.

## Reglas rápidas

- Una migración aplicada **no se edita**: si hay un error, se escribe otra.
- Nombre: `AAAAMMDDHHMMSS_s<squad>_<descripcion>.sql`, en UTC.
- Toda tabla nueva cumple las convenciones C-01 a C-14 del modelo canónico. Las pruebas fallan si una tabla con `tenant_id` queda sin política RLS.
- Las migraciones que tocan tablas del núcleo requieren aprobación del Squad 1.

## Cómo usar la base desde la aplicación

Cada solicitud abre una transacción y fija el contexto. Sin contexto, la aplicación no ve ninguna fila:

```sql
BEGIN;
SELECT set_config('app.tenant_id', '<uuid de la institución>', true),
       set_config('app.user_id',   '<uuid del usuario>', true);
-- consultas normales; RLS filtra por institución
COMMIT;
```

La aplicación no puede insertar en `logs_auditoria` directamente. Registra con:

```sql
SELECT fn_registrar_auditoria('core', 'LOGIN', '10.0.0.1'::inet, 'usuarios', '<id>', NULL, '{"rol":"DOCENTE"}'::jsonb);
SELECT * FROM fn_verificar_cadena_auditoria();
```

## Pendiente

- Aplicar la migración *contract* opt-in al piloto solo después del ensayo de restauración y backfill con sus datos, inventario de consumidores y ventana de compatibilidad. El procedimiento está en [`docs/core/OPERACION_CORE.md`](../08-ejecucion-sprints-y-auditorias/sprints-core/operacion-core.md).
- Job mensual que ejecute `fn_crear_particion_auditoria()`. La migración deja creados los próximos 12 meses.
- Cambiar `docker-compose.yml` para que el *init* solo cree roles (ADR-004). Mientras tanto funciona igual: la línea base se puede ejecutar de nuevo sin errores.
