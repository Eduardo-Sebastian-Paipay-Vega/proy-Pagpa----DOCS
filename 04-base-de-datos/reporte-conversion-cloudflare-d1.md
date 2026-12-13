# Reporte de conversión PostgreSQL → D1 (generado)

> Generado por `database/d1/scripts/pg-schema-to-d1.mjs` (SDD-2026-036). Regenerar tras cada cambio de esquema.
> Origen: 24 migraciones + 1 migración contract aplicadas en PGlite.

| Base | Tablas | Índices | Triggers |
| :--- | ---: | ---: | ---: |
| sms-core | 72 | 88 | 30 |
| sms-audit | 3 | 7 | 4 |

Cada elemento de esta lista es una regla que **deja de aplicarla la base de datos** y debe aplicarla
la capa de datos del Worker (`backend/src/db/`) con prueba que lo demuestre.

## CHECK no traducibles (validar en la aplicación)
- (ninguno)

## DEFAULT no traducibles (fijar en la aplicación)
- usuarios.created_by: `app_user_id()`
- personas.created_by: `app_user_id()`
- credenciales_institucionales.tenant_id: `app_tenant_id()`
- credenciales_institucionales.emitida_por: `app_user_id()`
- accesos_credencial.tenant_id: `app_tenant_id()`
- accesos_credencial.registrado_por: `app_user_id()`
- anios_lectivos.created_by: `app_user_id()`
- periodos_academicos.created_by: `app_user_id()`
- sedes.created_by: `app_user_id()`
- grados_secciones.created_by: `app_user_id()`
- evaluaciones.tenant_id: `app_tenant_id()`
- apoderados_estudiantes.created_by: `app_user_id()`
- archivos_media.tenant_id: `app_tenant_id()`
- archivos_media.created_by: `app_user_id()`
- matriculas.created_by: `app_user_id()`
- asistencias_alumnos.tenant_id: `app_tenant_id()`
- cursos.created_by: `app_user_id()`
- carga_lectiva.created_by: `app_user_id()`
- asistencias_docentes.tenant_id: `app_tenant_id()`
- asistencias_docentes.created_by: `app_user_id()`
- asistencias_practicantes.tenant_id: `app_tenant_id()`
- notificaciones.created_by: `app_user_id()`
- avisos_inasistencia.tenant_id: `app_tenant_id()`
- bloques_horarios.tenant_id: `app_tenant_id()`
- bloques_horarios.created_by: `app_user_id()`
- calificaciones.tenant_id: `app_tenant_id()`
- carnes_escolares.tenant_id: `app_tenant_id()`
- competencias.created_by: `app_user_id()`
- conclusiones_descriptivas.tenant_id: `app_tenant_id()`
- configuracion_institucional.created_by: `app_user_id()`
- consentimientos_datos.created_by: `app_user_id()`
- dias_no_lectivos.created_by: `app_user_id()`
- enlaces_acceso.created_by: `app_user_id()`
- envios_correo.created_by: `app_user_id()`
- escalas_calificacion.created_by: `app_user_id()`
- expedientes_adjuntos.tenant_id: `app_tenant_id()`
- expedientes_movimientos.tenant_id: `app_tenant_id()`
- horarios_clase.tenant_id: `app_tenant_id()`
- horarios_clase.created_by: `app_user_id()`
- noticias_galeria.tenant_id: `app_tenant_id()`
- perfiles_docentes.tenant_id: `app_tenant_id()`
- perfiles_docentes.created_by: `app_user_id()`
- permisos_dinamicos.created_by: `app_user_id()`
- plan_estudios.created_by: `app_user_id()`
- preferencias_notificacion.created_by: `app_user_id()`
- preferencias_usuario.tenant_id: `app_tenant_id()`
- preferencias_usuario.created_by: `app_user_id()`
- rangos_escala.created_by: `app_user_id()`
- roles_dinamicos.created_by: `app_user_id()`
- sesiones_usuario.created_by: `app_user_id()`
- usuario_roles.created_by: `app_user_id()`

## Índices omitidos
- personas.idx_personas_nombre_trgm (gin): reemplazar por columna normalizada o FTS5

## FK entre bases distintas (integridad en la aplicación)
- expedientes_movimientos → expedientes_mesa_partes (bases distintas: integridad en la aplicación)
- expedientes_movimientos → usuarios (bases distintas: integridad en la aplicación)
- expedientes_movimientos → instituciones (bases distintas: integridad en la aplicación)
- logs_auditoria → instituciones (bases distintas: integridad en la aplicación)
- squad3_grade_audit_history → squad3_gradebooks (bases distintas: integridad en la aplicación)

## Columnas generadas no traducibles
- (ninguno)

## Triggers con lógica PL/pgSQL (portar a TypeScript)
- instituciones.trg_instituciones_10_usuario_sistema → `fn_trg_instituciones_usuario_sistema`
- instituciones.trg_instituciones_20_configuracion → `fn_trg_instituciones_configuracion`
- instituciones.trg_seed_permisos_plantel → `fn_seed_permisos_plantel`
- credenciales_institucionales.trg_credenciales_verificacion → `fn_trg_codigo_verificacion_credencial`
- asistencias_docentes.trg_asist_docentes_auditoria → `fn_auditar_asistencia_docente`
- carnes_escolares.trg_carnes_escolares_verificacion → `fn_trg_codigo_verificacion_credencial`
- escalas_calificacion.trg_escalas_validar_vigente → `fn_validar_escala_vigente`
- squad3_grade_audit_history.trg_grade_history_core_audit → `fn_auditar_historial_notas_core`

## Notas
- `logs_auditoria`: PK compuesta (id, timestamp_utc) con `id` serial → `id INTEGER PRIMARY KEY AUTOINCREMENT` + UNIQUE (id, timestamp_utc).
- Vista materializada `vm_asistencia_mensual` → tabla `rs_asistencia_mensual` (recalculada por Cron/Queue).
- Vista materializada `vm_rendimiento_seccion` → tabla `rs_rendimiento_seccion` (recalculada por Cron/Queue).
- Datos de catálogo sembrados por las migraciones: metricas_impacto_ssu (5), permisos_core (20), roles (12).
- Sin RLS: el aislamiento por tenant lo aplica `tenantDb()` (03 §2).
- TIMESTAMPTZ → TEXT ISO-8601 UTC; DATE → TEXT YYYY-MM-DD; boolean → INTEGER 0/1; JSONB/arrays → TEXT JSON.
