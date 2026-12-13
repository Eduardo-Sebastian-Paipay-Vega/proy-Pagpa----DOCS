# Estado real de los 89 RF — 2026-11-22

Auditoría de solo lectura sobre la rama `sebas` (commit `7bac134c`) y la BD de Supabase configurada en `backend/.env`. Reemplaza en la práctica la columna *Estado* de [matriz-rf-arquitectura.md](matriz-rf-arquitectura.md) (2026-10-25), que queda como histórico.

## Cómo se clasificó

| Estado | Criterio |
|---|---|
| **Hecho** | Existe la cadena completa en código: pantalla que llama a un endpoint real de `backend/src/routes/`, que lee o escribe una tabla desplegada en Supabase. **Ninguno se ha probado todavía de punta a punta contra Supabase** (ver "Qué no se verificó") |
| **Parcial** | Falta una pieza: endpoint, tabla, parte del flujo, o el frontend lo resuelve en el cliente o solo en modo simulación |
| **No hecho** | Sin endpoint ni tabla desplegada; a lo sumo una pantalla en modo simulación |

Cada RF tiene exactamente un caso de uso (relación 1:1, 89 archivos `CU-*.md`).

## Resumen

| Estado | RF | % |
|---|---:|---:|
| Hecho (sin prueba E2E) | 50 | 56 % |
| Parcial | 29 | 33 % |
| No hecho | 10 | 11 % |
| **Total** | **89** | |

| Squad | Hecho | Parcial | No hecho | Total |
|---|---:|---:|---:|---:|
| S1 Core y Seguridad (M1, M2, M3, M12) | 20 | 2 | 0 | 22 |
| S2 Matrícula y Asistencia (M4–M7) | 8 | 11 | 5 | 24 |
| S3 Calificaciones (M8) | 9 | 4 | 2 | 15 |
| S4 Analítica (M9, M10) | 6 | 7 | 1 | 14 |
| S5 Secretaría y Portal (M11, M13) | 7 | 5 | 2 | 14 |

Lectura honesta: el núcleo (S1) está casi completo; Squad 2 es el más atrasado (docentes contratados y fichas de prácticas no existen); en S4 y S5 faltan sobre todo los **PDF** y los **reportes**, porque el backend solo genera el PDF de auditoría.

## Matriz

### Squad 1 — Core y Seguridad

| RF | CU | Nombre corto | Estado | Evidencia / qué falta |
|---|---|---|---|---|
| RF-01 | CU-SEG-01 | Login | Hecho | `POST /auth/login`; 33 sesiones en `sesiones_usuario` · **E2E Supabase (SDD-2026-028)**. *SDD-2026-028:* la clave fallida tardaba 80 s (bcrypt sobre todas las cuentas); corregido a ~1 s |
| RF-02 | CU-SEG-02 | Cierre de sesión e inactividad | Hecho | `/auth/logout`, `/auth/refresh-token` · **E2E Supabase (SDD-2026-028)** (token inválido tras cerrar sesión) |
| RF-03 | CU-SEG-03 | Restablecer contraseña | Hecho | `/auth/forgot-password`, `/auth/reset-password`, `enlaces_acceso` |
| RF-04 | CU-SEG-04 | RBAC | Hecho | `permisos_core` (20), `rol_permisos_core` (76), `requirePermission` |
| RF-05 | CU-USR-01 | Alta de personal | Hecho | `POST /users`, `/users/:id/invite` |
| RF-06 | CU-USR-02 | Importación masiva de usuarios | Hecho | `/users/import/preview` y `/commit` |
| RF-07 | CU-USR-03 | Sedes multi-tenant | Hecho | `/school/sites`; 1 institución, 1 sede |
| RF-08 | CU-USR-04 | Directorio de personal | Hecho | `GET /users`, `/users/persons?search=` |
| RF-09 | CU-USR-05 | Perfil y cambio de contraseña | Hecho | `PATCH /users/me`, `/users/me/change-password` |
| RF-10 | CU-INS-01 | Año lectivo y calendario | Hecho | `/school/years`, días no lectivos (0 filas) · **E2E Supabase (SDD-2026-028)** (alta de día no lectivo y su efecto en RF-48) |
| RF-11 | CU-INS-02 | Periodos académicos | Hecho | `/school/years/:id/periods`, `/periods/:id/close`; 4 periodos |
| RF-12 | CU-INS-03 | Niveles, grados y secciones | Hecho | `/school/years/:id/sections`; 27 secciones |
| RF-13 | CU-INS-04 | Escalas de calificación | Hecho | `/school/years/:id/scales` y aprobación. `escalas_calificacion` vacía en Supabase |
| RF-14 | CU-INS-05 | Parámetros y membretes | Hecho | `/school/institution`; `configuracion_institucional` (1) |
| RF-65 | CU-AUD-01 | Auditoría inmutable | Hecho | `fn_registrar_auditoria`, cadena de hash; 43 eventos en nov-2026 |
| RF-66 | CU-AUD-02 | Trazabilidad de notas y asistencias | Parcial | Historial de notas por trigger; **asistencia de alumnos sin trazabilidad** |
| RF-67 | CU-AUD-03 | Búsqueda de bitácoras | Hecho | `/audit/logs`, `/audit/verify-chain`, `/audit/export.pdf` |
| RF-68 | CU-AUD-04 | Ley N.° 29733 | Parcial | Consentimiento del apoderado y DNI cifrado. **Tablas con datos personales expuestas a la clave pública de Supabase** (ver BD) |
| RF-72 | CU-USR-06 | Edición y baja lógica | Hecho | `PATCH /users/:id`, `/deactivate`, `/reactivate` |
| RF-73 | CU-USR-07 | Reasignación de roles | Hecho | `PUT /users/:id/roles`. Las rutas `/users/dynamic-*` no tienen pantalla |
| RF-75 | CU-USR-08 | Apoderado con vínculo verificado | Hecho | `/guardians/*`. Tablas de vínculos vacías |
| RF-76 | CU-USR-09 | Notificaciones internas y correo | Hecho | `/notifications/*` y WebSocket `/api/v1/notifications/ws` |

### Squad 2 — Matrícula y Asistencia

| RF | CU | Nombre corto | Estado | Evidencia / qué falta |
|---|---|---|---|---|
| RF-15 | CU-ACD-01 | Padrón y filiación de estudiantes | Parcial | Personas y matrículas sí; **no hay edición de la ficha de filiación** del estudiante |
| RF-16 | CU-ACD-02 | Matrícula en secciones | Hecho | `POST /academics/enrollments`, cambio de estado; 1010 matrículas |
| RF-17 | CU-ACD-03 | Catálogo curricular y planes | Hecho | `/curriculum/courses`, `/study-plans`; 3 cursos, 10 competencias, 0 planes |
| RF-18 | CU-ACD-04 | Carga lectiva docente | Hecho | `/curriculum/teaching-loads` (0 filas) |
| RF-19 | CU-ACD-05 | Nóminas oficiales de aula | Parcial | Lista de matrícula por sección; **sin nómina oficial exportable** |
| RF-20 | CU-AST-01 | Asistencia en el aula | Parcial | El backend registra; **pasar lista desde el padrón no está en la pantalla** |
| RF-21 | CU-AST-02 | Kiosco de portería | Hecho | `POST /attendance/scan`; 1012 asistencias |
| RF-22 | CU-AST-03 | Justificación de inasistencias | Hecho | `PATCH /attendance/:id/justify` · **E2E Supabase (SDD-2026-028)** |
| RF-23 | CU-AST-04 | Récord por estudiante | Parcial | `GET /attendance/records`; **sin acumulados ni porcentajes** |
| RF-24 | CU-AST-05 | Alertas de ausentismo | Parcial | `/analytics/attendance/risk-dropout`; **sin generación ni envío de alertas** (solo consulta). *Corrección SDD-2026-026: la llamada a `/attendance/risk-dropout` citada antes era un comentario, no una llamada* |
| RF-25 | CU-AST-06 | Kiosco offline-first | Parcial | Cola IndexedDB + `POST /attendance/sync-batch`. Sigue abierta la decisión D-15 · **E2E Supabase (SDD-2026-028)** del lote |
| RF-26 | CU-AST-07 | Carnés con QR | Parcial | `/attendance/qr/issue`; 1010 carnés. **QR no escaneable (H-22) y sin impresión masiva en PDF** |
| RF-27 | CU-AST-08 | Tiempo real (WebSockets) | Parcial | Hay WebSocket, pero **solo difunde notificaciones, no asistencia** |
| RF-28 | CU-PRA-01 | Jornada de practicantes | Hecho | `POST /attendance/internships/check-in` (0 filas) |
| RF-29 | CU-PRA-02 | Docente guía del practicante | Parcial | Solo `tutor_docente_id` en cada marcación; **no hay asignación formal** |
| RF-30 | CU-PRA-03 | Horas acumuladas de prácticas | Parcial | Horas por jornada; **sin acumulado ni meta** |
| RF-31 | CU-PRA-04 | Ficha oficial de prácticas | No hecho | Sin endpoint ni PDF |
| RF-32 | CU-DOC-01 | Horas lectivas de contratados | No hecho | Sin endpoint. La tabla `asistencias_docentes` ya está aplicada (SDD-2026-025). *Corrección SDD-2026-026: `/attendance/teacher-shifts` aparece solo en un comentario; la pantalla ya avisa que no hay servicio.* **Bloqueado (SDD-2026-027):** no hay horario semanal (día, bloque, hora y aula por `carga_lectiva`), ni tipo de contrato, ni campo para el tema dictado, ni contrato de API en el diseño del Squad 2 |
| RF-33 | CU-DOC-02 | Justificación y reprogramación | No hecho | Ídem; además falta el modelo de la solicitud y su aprobación por Subdirección |
| RF-34 | CU-DOC-03 | Consolidado mensual de horas | No hecho | Ídem |
| RF-35 | CU-DOC-04 | Supervisión de cobertura | No hecho | Ídem; además faltan aulas con pabellón y piso |
| RF-74 | CU-PRA-05 | Conformidad del tutor | Hecho | `PATCH /attendance/internships/:id/validate` |
| RF-77 | CU-AST-09 | Aviso de inasistencia al apoderado | Hecho | Inserción en `avisos_inasistencia` + notificación. 0 avisos porque no hay vínculos de apoderado |
| RF-78 | CU-ACD-06 | Importación SIAGIE | Parcial | `POST /academics/enrollments/import-siagie` existe; **la pantalla no lee el archivo** (la importación avisa que no está disponible; *SDD-2026-030* retiró las filas de ejemplo) |

### Squad 3 — Calificaciones

| RF | CU | Nombre corto | Estado | Evidencia / qué falta |
|---|---|---|---|---|
| RF-36 | CU-NOT-01 | Rúbricas y evaluaciones | Parcial | `POST /grades/evaluations` crea criterios; **no se pueden editar ni eliminar** · **E2E Supabase (SDD-2026-028)** de la creación |
| RF-37 | CU-NOT-02 | Ingreso y publicación de notas | Hecho | `/grades/sheet`, `PATCH /grades/batch`, `POST /grades/publish` |
| RF-38 | CU-NOT-03 | Planilla Modo Excel | Hecho | `PlanillaModoExcelPanel` sobre `/grades/sheet` · **E2E Supabase (SDD-2026-028)** (lote, relectura y conflicto de versión) |
| RF-39 | CU-NOT-04 | Conclusiones descriptivas | Hecho | `/grades/conclusions/bank` (12), `PUT /grades/conclusions` |
| RF-40 | CU-NOT-05 | Borradores de practicantes | No hecho | El panel lo declara: no hay endpoint |
| RF-41 | CU-NOT-06 | Promedios automáticos | Parcial | **El backend no calcula promedios**; se calculan en el cliente |
| RF-42 | CU-NOT-07 | Cierre de periodo y bloqueo | Hecho | `POST /school/periods/:id/close` |
| RF-43 | CU-NOT-08 | Rectificación de notas | No hecho | Sin endpoint; la pantalla lo avisa |
| RF-44 | CU-NOT-09 | Consulta por el estudiante | Parcial | El apoderado sí; **la cuenta ESTUDIANTE no tiene endpoint** que resuelva su matrícula |
| RF-45 | CU-NOT-10 | Autoguardado | Hecho | Debounce en el cliente + `PATCH /grades/batch` |
| RF-46 | CU-NOT-11 | Conversión vigesimal ↔ CNEB | Hecho | `toCnebLiteral` en `grades.routes.ts` · **E2E Supabase (SDD-2026-028)** |
| RF-79 | CU-NOT-12 | Actividades evaluativas | Hecho | `/curriculum/activities` |
| RF-80 | CU-NOT-13 | Carga de notas desde Excel | Hecho | `POST /grades/import-excel` (exceljs) |
| RF-81 | CU-NOT-14 | Plazos y alertas a docentes | Hecho | `/curriculum/deadlines`, `/curriculum/alerts` |
| RF-82 | CU-NOT-15 | Consulta del apoderado | Parcial | Notas sí; **tareas y exámenes del calendario no están en su vista** |

### Squad 4 — Analítica y Dashboards

| RF | CU | Nombre corto | Estado | Evidencia / qué falta |
|---|---|---|---|---|
| RF-47 | CU-MAP-01 | Mapa de calor de rendimiento | Hecho | `/analytics/academic/heatmap`, `vm_rendimiento_seccion` |
| RF-48 | CU-MAP-02 | Mapa de calor de asistencia | Parcial | *SDD-2026-027:* `GET /analytics/attendance/daily-heatmap` (día × sección, rango y nivel, excluye `dias_no_lectivos`) y cuadrícula en *Mapas de calor › Asistencia*. Falta la excepción 4a (vista de asistencia docente), que depende de RF-32 |
| RF-49 | CU-MAP-03 | Drill-down | Parcial | Detalle por sección; sin navegación a curso ni alumno desde el mapa |
| RF-50 | CU-MAP-04 | Comparativo entre secciones | Parcial | Se arma en el cliente con los datos del mapa |
| RF-51 | CU-MAP-05 | Asignaturas de mayor riesgo | Parcial | Ídem |
| RF-52 | CU-DSH-01 | Tablero de Dirección | Parcial | `TableroDirectivoPanel` reutiliza otros endpoints; **sin KPIs propios** (el hub no tiene servicio de KPIs) |
| RF-53 | CU-DSH-02 | Tablero de Coordinación | Hecho | `/analytics/compliance/teachers` |
| RF-54 | CU-DSH-03 | Tablero del docente | Parcial | Sin endpoint de "clases del día" |
| RF-55 | CU-DSH-04 | Alertas de deserción | Parcial | `/analytics/attendance/risk-dropout`; repitencia no se calcula |
| RF-56 | CU-DSH-05 | Ficha 360° | Hecho | `/analytics/student/:id/radar-360` |
| RF-57 | CU-DSH-06 | Impacto SSU | Hecho | `/analytics/ssu/impact`; 5 métricas |
| RF-58 | CU-DSH-07 | Reporte de diagnóstico | No hecho | Sin endpoint ni documento |
| RF-83 | CU-DSH-08 | Cumplimiento de registro de notas | Hecho | `/analytics/compliance/teachers`, `v_avance_registro_notas` |
| RF-89 | CU-DSH-09 | Agenda de citas | Hecho | `/analytics/appointments*` |

### Squad 5 — Secretaría y Portal

| RF | CU | Nombre corto | Estado | Evidencia / qué falta |
|---|---|---|---|---|
| RF-59 | CU-REP-01 | Libretas en PDF | Parcial | `POST /documents/issue` registra el documento y su hash; **no genera el PDF** |
| RF-60 | CU-REP-02 | Verificación pública por QR | Hecho | `GET /public/verify/:token`; 1 documento emitido |
| RF-61 | CU-REP-03 | Cuadro de mérito | Hecho | `/analytics/academic/merit-ranking` |
| RF-62 | CU-REP-04 | Registro auxiliar y actas | Parcial | Tipo `ACTA_OFICIAL` registrable; **sin PDF** |
| RF-63 | CU-REP-05 | Reportes de asistencia | Parcial | Solo listado de registros; sin consolidado multiactor |
| RF-64 | CU-REP-06 | Exportación PDF / Excel | Parcial | PDF de auditoría y archivo SIAGIE; no hay exportación general |
| RF-69 | CU-PUB-01 | Cartelera de comunicados | Hecho | `/portal/announcements` (0 comunicados) · **E2E Supabase (SDD-2026-028)** (comunicado sin publicar) |
| RF-70 | CU-PUB-02 | Calendario cívico | No hecho | Sin endpoint público |
| RF-71 | CU-PUB-03 | Portal institucional | Hecho | `GET /public/portal/:codigoModular` |
| RF-84 | CU-PUB-04 | Gestor de noticias | Parcial | `/portal/news`; **galería y publicación programada sin verificar** |
| RF-85 | CU-PUB-05 | Facebook | No hecho | `integraciones_redes` sin uso en el backend. ~~Simulación en ruta productiva~~ — *SDD-2026-029:* `POST /portal/news` con `compartirFacebook = true` responde `501 FACEBOOK_NOT_INTEGRATED` y el panel ya no ofrece la opción. Falta la integración real con la Graph API |
| RF-86 | CU-TRA-01 | Mesa de partes | Hecho | `/public/mesa-partes/*`, `/portal/mesa-partes/*`. Movimientos y adjuntos sin RLS hasta aplicar la migración |
| RF-87 | CU-TRA-02 | Certificados y constancias | Hecho | `/documents/requests*` |
| RF-88 | CU-REP-07 | Archivo SIAGIE | Hecho | `/portal/siagie/exports` |

## Base de datos (Supabase)

- **Conexión:** el backend usa `pg` directo con el rol de aplicación; ningún código usa la API REST de Supabase (`supabase-js`).
- **Migraciones (al auditar):** 16 de 17 aplicadas. Faltaba `20261122000100_s2_s5_cierre_brechas` (asistencia docente, RLS de expedientes y `vm_asistencia_mensual`).
- **Datos:** 1 institución, 1015 usuarios, 1010 matrículas, 1010 carnés, 1012 asistencias, 27 secciones, 10 calificaciones. Casi todo lo demás está vacío.
- **Actualización (Fase 1, `SDD-2026-025`):** aplicadas `20261122000100` y `20261122000200`; `pgmigrations` registra 18. Los roles `anon` y `authenticated` ya no tienen permisos sobre tablas ni funciones del sistema (el asesor pasó de 30 errores a 1, de PostGIS). La descripción siguiente es el estado **antes** de la Fase 1. Sigue pendiente la RLS de las 12 tablas antiguas para el rol de la aplicación.
- **Actualización (Fase 3, `SDD-2026-027`):** `20261122000300` aplicada (19 en `pgmigrations`). Las 8 tablas transaccionales restantes tienen `tenant_id`, FK compuestas y RLS; con el rol del backend los conteos no cambiaron y sin contexto se ven 0 filas. Quedan sin `tenant_id`, por decisión del modelo, `banco_conclusiones_cneb` y `metricas_impacto_ssu`. Las lecturas de `/analytics/*` (salvo citas) exigen `reports:read`; antes bastaba con iniciar sesión.
- **Seguridad (crítico, antes de la Fase 1):**
  - 12 tablas de dominio sin RLS ni `tenant_id`; los roles `anon` y `authenticated` de Supabase pueden leerlas **y escribirlas** con la clave pública: `calificaciones`, `asistencias_alumnos`, `carnes_escolares`, `evaluaciones`, `expedientes_movimientos`, `expedientes_adjuntos`, entre otras.
  - Las particiones `logs_auditoria_AAAA_MM` no tienen RLS propia: consultadas directamente, `anon` lee la bitácora completa. `vm_rendimiento_seccion` también es legible por `anon`.
  - 16 funciones `SECURITY DEFINER` ejecutables por `anon` vía `/rest/v1/rpc/`, incluidas `fn_operador_preparar_admin` y `fn_operador_configurar`.
  - Las migraciones hacen `REVOKE ... FROM PUBLIC`, pero Supabase concede permisos **explícitos** a `anon` y `authenticated`, que ese `REVOKE` no quita.
- **Esquema ajeno:** hay esquemas vacíos que no son de este proyecto (`booking`, `chat`, `geo`, `iam`, `identity_ctx`, `squad3`…) y funciones en `public` que no salen de las migraciones (`gdpr_hard_delete`, `current_tenant_id`, `set_updated_at`).

## Qué no se verificó

- ~~Ningún RF "Hecho" se probó de punta a punta contra Supabase~~ — *SDD-2026-028:* `npm run test:e2e:supabase` (7 pruebas) recorre RF-01, RF-02, RF-10, RF-22, RF-25, RF-36, RF-38, RF-46, RF-48, RF-69 y el permiso de la analítica, con relectura desde la BD y limpieza. El resto de RF "Hecho" sigue sin prueba E2E.
- **Redis es obligatorio en producción:** sin él, el backend responde 503 a toda petición autenticada (rate limit del login y lista negra de tokens). El despliegue sobre Supabase aún no tiene Redis; el E2E usa un servidor RESP mínimo en memoria solo para pruebas.
- No se revisaron uno por uno los criterios de aceptación de cada CU; la clasificación se basa en la existencia de la cadena pantalla → endpoint → tabla.
- ~~Squads 3 y 4 no pasaron por la auditoría anti-mock de las fases A–E~~ — resuelto en `SDD-2026-026`: errores visibles, RF-43 sin mutación falsa y Ficha 360° sin valores inventados cuando faltan datos. El estado de cada RF no cambia.
