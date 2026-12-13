# Diccionario de Datos y Relaciones ER — school-management-system

Fuente única viva generada automáticamente por `/db-guardian`. Última actualización: **2026-12-13** · Tablas: **83** · Relaciones FK: **263** · Cambios registrados: **3**.

---

## 1. Diagrama Entidad-Relación (ER)

```mermaid
erDiagram
    accesos_credencial {
        UUID id PK
        UUID tenant_id FK
        UUID credencial_id
        UUID persona_id
        CHAR_3_ estamento
        DATE fecha
        TIME hora_registro
        VARCHAR_20_ origen
        UUID registrado_por
        TIMESTAMPTZ created_at
    }
    actividades_evaluativas {
        UUID id PK
        UUID tenant_id FK
        UUID evaluacion_id FK
        UUID seccion_id FK
        UUID curso_id
        UUID docente_id FK
        UUID periodo_id FK
        VARCHAR_12_ tipo
        VARCHAR_150_ titulo
        TEXT descripcion
        VARCHAR_150_ competencia
        TIMESTAMP fecha_programada
        TEXT adjunto_url
        VARCHAR_12_ estado
        TEXT motivo_anulacion
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    alertas_docentes {
        UUID id PK
        UUID tenant_id FK
        UUID plazo_id FK
        UUID docente_id FK
        UUID seccion_id FK
        UUID curso_id
        VARCHAR_16_ nivel
        NUMERIC_5_2_ avance_porcentaje
        TIMESTAMP emitida_en
        TIMESTAMP cerrada_en
    }
    anios_lectivos {
        UUID id PK
        UUID tenant_id FK
        INT anio
        DATE fecha_inicio
        DATE fecha_fin
        BOOLEAN activo
        TIMESTAMP created_at
        TIMESTAMPTZ updated_at
        TEXT created_by FK
    }
    apoderados_estudiantes {
        UUID id PK
        UUID tenant_id FK
        UUID apoderado_id FK
        UUID estudiante_id FK
        VARCHAR_20_ parentesco
        BOOLEAN activo
        UUID vinculado_por FK
        TIMESTAMP created_at
        TIMESTAMPTZ updated_at
        TEXT created_by FK
        TIMESTAMPTZ confirmado_en
    }
    archivos_media {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_20_ categoria
        VARCHAR_140_ nombre_archivo
        TEXT clave_storage
        TEXT url_publica
        VARCHAR_30_ mime_type
        INTEGER tamano_bytes
        VARCHAR_200_ texto_alternativo
        TIMESTAMPTZ created_at
        UUID created_by FK
    }
    asistencias_alumnos {
        UUID id PK
        UUID matricula_id FK
        DATE fecha
        TIME hora_registro
        estado_asistencia_enum estado
        origen_asistencia_enum origen
        BOOLEAN justificada
        TEXT observacion
        TIMESTAMP created_at
        UUID tenant_id
        fk_asistencias_alumnos_matricula_tenant CONSTRAINT FK
    }
    asistencias_docentes {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id
        UUID docente_id
        UUID carga_lectiva_id
        DATE fecha
        SMALLINT bloque
        TIME hora_programada_inicio
        TIME hora_programada_fin
        TIME hora_ingreso
        TIME hora_salida
        NUMERIC_4_2_ horas_dictadas
        VARCHAR_12_ estado
        TEXT motivo
        DATE fecha_reprogramada
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    asistencias_docentes_contratados {
        UUID id PK
        UUID docente_id FK
        DATE fecha
        NUMERIC_3_1_ horas_dictadas
        VARCHAR_200_ tema_sesion
        BOOLEAN es_reprogramacion
    }
    asistencias_practicantes {
        UUID id PK
        UUID practicante_id FK
        DATE fecha
        TIME hora_entrada
        TIME hora_salida
        NUMERIC_4_2_ horas_computadas
        TEXT actividad_descripcion
        BOOLEAN validado_tutor
        UUID tutor_guia_id FK
        VARCHAR_10_ estado_validacion
        TEXT comentario_tutor
        UUID validado_por FK
        TIMESTAMP validado_en
        UUID tutor_docente_id FK
        TIME hora_ingreso
        BOOLEAN validado_por_tutor
        TEXT observaciones
        TIMESTAMP created_at
        UUID tenant_id
        fk_asistencias_practicantes_practicante_tenant CONSTRAINT FK
    }
    auditoria_pendiente {
        INTEGER id PK
        TEXT tenant_id FK
        TEXT evento
        TEXT momento
        TEXT reclamado_hasta
        INTEGER intentos
        TEXT created_at
    }
    avisos_inasistencia {
        UUID id PK
        UUID asistencia_id FK
        UUID apoderado_id FK
        VARCHAR_12_ tipo
        UUID notificacion_id FK
        TIMESTAMP enviado_en
        UUID tenant_id
        fk_avisos_inasistencia_asistencia_tenant CONSTRAINT FK
    }
    banco_conclusiones_cneb {
        SERIAL id PK
        VARCHAR_50_ area_curricular
        VARCHAR_150_ competencia
        nivel_logro_cneb_enum nivel_logro
        TEXT texto_plantilla
    }
    bloques_horarios {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_10_ nivel
        VARCHAR_10_ turno
        SMALLINT numero
        VARCHAR_60_ nombre
        VARCHAR_15_ tipo
        TIME hora_inicio
        TIME hora_fin
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    calificaciones {
        BOOLEAN publicada
        TIMESTAMP publicada_en
        UUID id PK
        UUID evaluacion_id FK
        UUID matricula_id FK
        NUMERIC_4_2_ nota_vigesimal
        nivel_logro_cneb_enum nota_literal
        INT version_lock
        UUID registrado_por FK
        TIMESTAMP updated_at
        UUID tenant_id
        fk_calificaciones_matricula_tenant CONSTRAINT FK
    }
    carga_lectiva {
        UUID id PK
        UUID tenant_id FK
        UUID seccion_id
        UUID curso_id
        UUID docente_id
        SMALLINT horas_semanales
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    carnes_escolares {
        UUID id PK
        UUID estudiante_id FK
        VARCHAR_64_ codigo_qr_token
        DATE fecha_emision
        BOOLEAN activo
        UUID tenant_id
        CHAR_48_ codigo_verificacion
        TEXT revocada_en
        fk_carnes_escolares_estudiante_tenant CONSTRAINT FK
    }
    citas_apoderados {
        UUID id PK
        UUID tenant_id FK
        UUID franja_id FK
        UUID apoderado_id FK
        UUID estudiante_id FK
        TEXT motivo
        BOOLEAN convocada_por_docente
        VARCHAR_20_ estado
        TEXT acuerdos
        TIMESTAMP created_at
        fk_citas_estudiante CONSTRAINT FK
    }
    competencias {
        UUID id PK
        UUID tenant_id FK
        UUID curso_id
        VARCHAR_200_ nombre
        SMALLINT orden
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    comunicados_cartelera {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_200_ titulo
        TEXT cuerpo
        VARCHAR_50_ categoria
        UUID publicado_por FK
        BOOLEAN publicado
        DATE fecha_publicacion
        TEXT archivo_adjunto_url
    }
    conclusiones_descriptivas {
        UUID id PK
        UUID matricula_id FK
        UUID curso_id
        UUID periodo_id FK
        TEXT conclusion_texto
        BOOLEAN es_banco
        TIMESTAMP updated_at
        UUID tenant_id
        fk_conclusiones_descriptivas_matricula_tenant CONSTRAINT FK
    }
    configuracion_institucional {
        UUID tenant_id PK,FK
        VARCHAR_40_ zona_horaria
        TEXT escudo_url
        TEXT membrete_texto
        SMALLINT tolerancia_tardanza_min
        NUMERIC_5_2_ umbral_ausentismo_pct
        SMALLINT minutos_inactividad_sesion
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    consentimientos_datos {
        UUID id PK
        UUID tenant_id FK
        UUID usuario_id FK
        VARCHAR_20_ version_texto
        TIMESTAMP aceptado_en
        VARCHAR_45_ ip_origen
        TIMESTAMP revocado_en
        TEXT persona_id
        TIMESTAMPTZ created_at
        TEXT updated_at
        TEXT created_by FK
    }
    credenciales_institucionales {
        UUID id PK
        UUID tenant_id FK
        UUID persona_id
        CHAR_3_ estamento
        VARCHAR_60_ cargo
        CHAR_64_ codigo_qr_token
        CHAR_48_ codigo_verificacion
        TIMESTAMPTZ fecha_emision
        DATE vigencia_hasta
        BOOLEAN activo
        TIMESTAMPTZ revocada_en
        VARCHAR_200_ motivo_revocacion
        UUID emitida_por
    }
    cuadros_merito {
        UUID id PK
        UUID seccion_id FK
        UUID periodo_id FK
        UUID matricula_id FK
        INT puesto
        NUMERIC_4_2_ promedio_ponderado
    }
    cursos {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_10_ nivel
        VARCHAR_100_ nombre
        VARCHAR_20_ codigo_cneb
        BOOLEAN es_taller
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
        SMALLINT grado
        INTEGER horas_semanales
        INTEGER orden
    }
    dias_no_lectivos {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id
        DATE fecha
        VARCHAR_13_ tipo
        VARCHAR_150_ motivo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    documentos_emitidos {
        UUID id PK
        UUID tenant_id FK
        tipo_documento_escolar_enum tipo
        UUID estudiante_id FK
        VARCHAR_64_ token_verificacion
        VARCHAR_64_ hash_sha256
        JSONB metadata_snapshot_json
        UUID emitido_por FK
        TIMESTAMP fecha_emision
        BOOLEAN activo
        fk_documentos_estudiante CONSTRAINT FK
    }
    enlaces_acceso {
        UUID id PK
        UUID tenant_id FK
        UUID usuario_id
        VARCHAR_16_ proposito
        CHAR_64_ token_hash
        TIMESTAMPTZ expira_en
        TIMESTAMPTZ usado_en
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    envios_correo {
        UUID id PK
        UUID notificacion_id FK
        VARCHAR_10_ estado
        INT intentos
        TEXT ultimo_error
        TIMESTAMP enviado_en
        UUID tenant_id
        TEXT created_at
        TEXT updated_at
        TEXT created_by FK
        timestamptz proximo_intento_en
    }
    escalas_calificacion {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id
        VARCHAR_10_ nivel
        VARCHAR_16_ modalidad
        VARCHAR_11_ estado
        UUID aprobada_por
        TIMESTAMPTZ aprobada_en
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    evaluaciones {
        UUID id PK
        UUID seccion_id FK
        UUID curso_id
        UUID docente_id FK
        UUID periodo_id FK
        VARCHAR_100_ nombre
        NUMERIC_3_2_ peso
        BOOLEAN cerrada
        TIMESTAMP created_at
        UUID tenant_id
        fk_evaluaciones_seccion_tenant CONSTRAINT FK
    }
    expedientes_adjuntos {
        UUID id PK
        UUID expediente_id FK
        TEXT archivo_url
        VARCHAR_200_ nombre_original
        VARCHAR_50_ mime_type
        INT tamano_bytes
        UUID tenant_id
    }
    expedientes_correlativos {
        UUID tenant_id PK,FK
        INT anio PK
        INT ultimo
    }
    expedientes_mesa_partes {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_20_ numero
        VARCHAR_12_ tipo
        VARCHAR_200_ asunto
        TEXT descripcion
        VARCHAR_150_ solicitante_nombre
        CHAR_8_ solicitante_dni
        VARCHAR_100_ solicitante_email
        VARCHAR_20_ solicitante_telefono
        UUID usuario_id FK
        CHAR_64_ codigo_seguimiento_hash
        VARCHAR_60_ area_asignada
        VARCHAR_12_ estado
        DATE plazo_vence
        TEXT respuesta
        TIMESTAMP respondido_en
        TIMESTAMP created_at
    }
    expedientes_movimientos {
        BIGSERIAL id PK
        UUID expediente_id FK
        VARCHAR_30_ accion
        VARCHAR_60_ de_area
        VARCHAR_60_ a_area
        TEXT comentario
        UUID usuario_id FK
        TIMESTAMP created_at
        UUID tenant_id
    }
    exportaciones_siagie {
        UUID id PK
        UUID tenant_id FK
        UUID periodo_id FK
        UUID seccion_id FK
        VARCHAR_12_ tipo
        CHAR_64_ archivo_hash
        UUID generado_por FK
        TIMESTAMP generado_en
        VARCHAR_22_ estado
        UUID cargada_por FK
        TIMESTAMP cargada_en
    }
    fichas_apoderados_verificados {
        uuid id PK
        uuid tenant_id FK
        uuid fuente_ficha_id
        uuid estudiante_id
        char_64_ apoderado_documento_hash
        varchar_20_ parentesco
        timestamptz verificado_en
        timestamptz revocado_en
        timestamptz registrado_en
    }
    franjas_atencion {
        UUID id PK
        UUID tenant_id FK
        UUID docente_id FK
        TIMESTAMP inicio
        TIMESTAMP fin
        VARCHAR_12_ modalidad
        TEXT lugar_o_enlace
    }
    grade_audit_history {
        UUID id PK
        VARCHAR_50_ tenant_id
        UUID book_id
        VARCHAR_40_ action
        JSONB before_state
        JSONB after_state
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by
    }
    gradebooks {
        UUID id PK
        VARCHAR_50_ tenant_id
        INTEGER revision
        JSONB state
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by
    }
    grados_secciones {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_50_ nivel
        INT grado
        CHAR_1_ seccion
        INT aforo_maximo
        UUID tutor_id FK
        TIMESTAMP created_at
        UUID anio_lectivo_id
        TEXT sede_id
        TEXT updated_at
        TEXT created_by FK
    }
    horarios_clase {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id
        UUID seccion_id
        UUID curso_id
        UUID docente_id
        SMALLINT dia_semana
        UUID bloque_id
        VARCHAR_60_ aula_fisica
        BOOLEAN publicado
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    importaciones_nomina {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id FK
        VARCHAR_200_ archivo_nombre
        CHAR_64_ archivo_hash
        INT total_filas
        INT creados
        INT actualizados
        INT rechazados
        JSONB detalle_rechazos
        UUID importado_por FK
        TIMESTAMP created_at
    }
    importaciones_notas {
        UUID id PK
        UUID tenant_id FK
        UUID seccion_id FK
        UUID curso_id
        UUID periodo_id FK
        UUID docente_id FK
        CHAR_64_ firma_plantilla
        CHAR_64_ archivo_hash
        INT nuevas
        INT modificadas
        INT rechazadas
        JSONB detalle_rechazos
        TIMESTAMP created_at
    }
    instituciones {
        UUID id PK
        VARCHAR_10_ codigo_modular
        VARCHAR_150_ nombre
        VARCHAR_50_ nivel_educativo
        TEXT direccion
        VARCHAR_20_ telefono
        BOOLEAN activo
        TIMESTAMP created_at
        TIMESTAMP updated_at
        TEXT escudo_url
        TEXT membrete_texto
        UUID created_by
        varchar_20_ estado_tenant
        ck_instituciones_estado_activo CONSTRAINT
    }
    integraciones_redes {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_20_ proveedor
        VARCHAR_50_ pagina_id
        VARCHAR_150_ pagina_nombre
        BYTEA token_cifrado
        TIMESTAMP token_expira_en
        VARCHAR_16_ estado
        UUID conectada_por FK
        TIMESTAMP updated_at
    }
    invitaciones_apoderado {
        UUID id PK
        UUID tenant_id FK
        UUID apoderado_id FK
        UUID estudiante_id FK
        CHAR_64_ token_hash
        TIMESTAMP expira_en
        TIMESTAMP usada_en
        UUID creada_por FK
        TIMESTAMP created_at
        fk_invitaciones_estudiante CONSTRAINT FK
    }
    logs_auditoria {
        BIGSERIAL id PK
        UUID tenant_id FK
        UUID usuario_id FK
        VARCHAR_50_ modulo
        VARCHAR_50_ accion
        VARCHAR_50_ tabla_afectada
        VARCHAR_50_ registro_id
        VARCHAR_45_ ip_origen
        TEXT user_agent
        JSONB payload_anterior
        JSONB payload_nuevo
        TIMESTAMP timestamp_utc
        UUID request_id
        CHAR_64_ hash_previo
        CHAR_64_ hash_registro
    }
    logs_auditoria_v2 {
        INTEGER id PK
        TEXT tenant_id
        TEXT usuario_id
        TEXT modulo
        TEXT accion
        TEXT tabla_afectada
        TEXT registro_id
        TEXT ip_origen
        TEXT user_agent
        TEXT request_id
        TEXT payload_anterior
        TEXT payload_nuevo
        TEXT hash_previo
        TEXT hash_registro
        TEXT timestamp_utc
    }
    matriculas {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id FK
        UUID estudiante_id FK
        UUID seccion_id FK
        estado_matricula_enum estado
        DATE fecha_matricula
        TIMESTAMP created_at
        DATE fecha_retiro
        TEXT motivo_retiro
        TEXT updated_at
        TEXT created_by FK
    }
    metricas_impacto_ssu {
        SERIAL id PK
        VARCHAR_100_ integrante_nombre
        NUMERIC_5_2_ horas_acumuladas
        NUMERIC_5_2_ meta_horas
        VARCHAR_100_ modulo_responsable
        TIMESTAMP updated_at
    }
    noticias {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_200_ titulo
        VARCHAR_220_ slug
        VARCHAR_300_ resumen
        TEXT cuerpo_html
        TEXT portada_url
        VARCHAR_200_ portada_alt
        VARCHAR_50_ categoria
        TEXT__ etiquetas
        VARCHAR_12_ estado
        TIMESTAMP publicar_en
        TIMESTAMP publicada_en
        UUID autor_id FK
        UUID aprobada_por FK
        BOOLEAN compartir_facebook
        VARCHAR_100_ facebook_post_id
        VARCHAR_12_ facebook_estado
        TIMESTAMP created_at
        TIMESTAMP updated_at
    }
    noticias_galeria {
        UUID id PK
        UUID noticia_id FK
        TEXT imagen_url
        TEXT miniatura_url
        VARCHAR_200_ texto_alternativo
        INT orden
        UUID tenant_id
        fk_noticias_galeria_noticia_tenant CONSTRAINT FK
    }
    notificaciones {
        UUID id PK
        UUID tenant_id FK
        UUID usuario_id FK
        VARCHAR_40_ categoria
        VARCHAR_10_ prioridad
        VARCHAR_150_ titulo
        TEXT mensaje
        TEXT enlace
        TIMESTAMP leida_en
        TIMESTAMP created_at
        TIMESTAMPTZ updated_at
        TEXT created_by FK
        fk_notificaciones_usuario CONSTRAINT FK
    }
    operaciones_tenant {
        uuid id PK
        uuid solicitud_id
        uuid tenant_id FK
        varchar_10_ codigo_modular
        varchar_32_ accion
        varchar_120_ actor_operador
        text motivo
        timestamptz registrado_en
    }
    perfiles_docentes {
        UUID id PK
        UUID tenant_id FK
        UUID usuario_id
        VARCHAR_120_ especialidad
        VARCHAR_120_ grado_academico
        VARCHAR_600_ biografia_corta
        TEXT foto_url
        BOOLEAN visible_en_portal
        SMALLINT orden_portal
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    periodos_academicos {
        UUID id PK
        UUID anio_lectivo_id FK
        periodo_academico_tipo_enum tipo
        INT numero
        DATE fecha_inicio
        DATE fecha_fin
        TIMESTAMP fecha_limite_notas
        BOOLEAN cerrado
        UUID cerrado_por FK
        TIMESTAMP fecha_cierre
        UUID tenant_id
        TEXT created_at
        TEXT updated_at
        TEXT created_by FK
    }
    permisos_core {
        varchar_80_ codigo PK
        varchar_200_ descripcion
    }
    permisos_dinamicos {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_80_ codigo
        VARCHAR_120_ nombre
        VARCHAR_60_ modulo
        VARCHAR_30_ ambito_silencioso
        TEXT descripcion
        BOOLEAN activo
        TIMESTAMPTZ created_at
        UUID created_by
    }
    personas {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_13_ tipo_documento
        BYTEA documento_cifrado
        CHAR_64_ documento_hash
        CHAR_4_ documento_ultimos4
        VARCHAR_100_ nombres
        VARCHAR_100_ apellido_paterno
        VARCHAR_100_ apellido_materno
        DATE fecha_nacimiento
        CHAR_1_ sexo
        VARCHAR_254_ email
        VARCHAR_20_ telefono
        TEXT foto_url
        VARCHAR_20_ codigo_siagie
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by
        TEXT nombre_busqueda
    }
    plan_estudios {
        UUID id PK
        UUID tenant_id FK
        UUID anio_lectivo_id
        VARCHAR_10_ nivel
        SMALLINT grado
        UUID curso_id
        SMALLINT horas_semanales
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    plazos_registro_notas {
        UUID id PK
        UUID tenant_id FK
        UUID periodo_id FK
        UUID evaluacion_id FK
        TIMESTAMP fecha_limite
        INT dias_recordatorio
        INT umbral_llamado_dias
        UUID creado_por FK
        TIMESTAMP created_at
    }
    preferencias_notificacion {
        UUID usuario_id PK,FK
        VARCHAR_40_ categoria PK
        BOOLEAN por_correo
        UUID tenant_id
        TEXT created_at
        TEXT updated_at
        TEXT created_by FK
        ck_preferencia_seguridad_correo CONSTRAINT
    }
    preferencias_usuario {
        UUID tenant_id PK,FK
        UUID usuario_id PK
        tema_interfaz_enum tema
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    rangos_escala {
        UUID id PK
        UUID tenant_id FK
        UUID escala_id
        nivel_logro_cneb_enum nivel_logro
        NUMERIC_4_2_ nota_minima
        NUMERIC_4_2_ nota_maxima
        VARCHAR_150_ descripcion
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    rol_dinamico_permisos {
        UUID tenant_id PK,FK
        UUID rol_dinamico_id PK,FK
        VARCHAR_80_ permiso_codigo PK
        BOOLEAN activo
        TIMESTAMPTZ created_at
    }
    rol_permisos_core {
        uuid tenant_id PK,FK
        int rol_id PK,FK
        varchar_80_ permiso_codigo PK,FK
        timestamptz created_at
        uuid created_by FK
    }
    roles {
        SERIAL id PK
        rol_usuario_enum codigo
        VARCHAR_50_ nombre
        TEXT descripcion
        VARCHAR_30_ ambito_silencioso
    }
    roles_dinamicos {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_60_ codigo
        VARCHAR_100_ nombre
        VARCHAR_30_ ambito_silencioso
        INT prioridad_distincion
        TEXT descripcion
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by
    }
    rs_asistencia_mensual {
        TEXT tenant_id
        TEXT anio_lectivo_id
        TEXT grado_seccion_id
        TEXT mes
        INTEGER estudiantes
        INTEGER total_registros
        INTEGER presentes
        INTEGER tardanzas
        INTEGER faltas_justificadas
        INTEGER faltas_injustificadas
        REAL porcentaje_asistencia
        TEXT refrescado_en
    }
    rs_rendimiento_seccion {
        TEXT tenant_id
        TEXT seccion_id
        TEXT nivel
        INTEGER grado
        TEXT seccion
        TEXT periodo_id
        REAL promedio_seccion_vigesimal
        INTEGER total_desaprobados
        INTEGER total_destacados
        TEXT refrescado_en
    }
    sedes {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_120_ nombre
        TEXT direccion
        BOOLEAN activo
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    sesiones_usuario {
        UUID id PK
        UUID tenant_id FK
        UUID usuario_id
        UUID familia_id
        CHAR_64_ refresh_hash
        UUID access_jti
        INTEGER version_auth
        TIMESTAMPTZ expira_en
        TIMESTAMPTZ ultima_actividad_en
        TIMESTAMPTZ revocada_en
        TIMESTAMPTZ created_at
        TIMESTAMPTZ updated_at
        UUID created_by FK
    }
    solicitudes_certificado {
        UUID id PK
        UUID tenant_id FK
        tipo_documento_escolar_enum tipo
        UUID estudiante_id FK
        UUID__ periodos
        TEXT motivo
        UUID solicitante_usuario_id FK
        CHAR_8_ solicitante_dni
        VARCHAR_100_ solicitante_email
        VARCHAR_12_ estado
        TEXT observacion
        UUID documento_id FK
        UUID aprobado_por FK
        TIMESTAMP emitido_en
        TIMESTAMP descarga_expira_en
        TIMESTAMP created_at
        fk_solicitudes_estudiante CONSTRAINT FK
    }
    squad3_grade_audit_history {
        TEXT id PK
        TEXT tenant_id
        TEXT book_id
        TEXT action
        TEXT before_state
        TEXT after_state
        TEXT created_at
        TEXT updated_at
        TEXT created_by
    }
    squad3_gradebooks {
        TEXT id PK
        TEXT tenant_id
        INTEGER revision
        TEXT state
        TEXT created_at
        TEXT updated_at
        TEXT created_by
    }
    tenant_config_operativa {
        uuid tenant_id PK,FK
        text__ origenes_permitidos
        varchar_254_ correo_remitente
        integer limite_rpm
        integer limite_jobs
        timestamptz created_at
        timestamptz updated_at
        uuid created_by
    }
    usuario_roles {
        UUID usuario_id PK,FK
        INT rol_id PK,FK
        UUID id
        TEXT tenant_id FK
        INTEGER activo
        TEXT revocado_en
        TEXT created_at
        TEXT updated_at
        TEXT created_by FK
        KEY__id_ PRIMARY FK
    }
    usuario_roles_dinamicos {
        UUID tenant_id PK,FK
        UUID usuario_id PK,FK
        UUID rol_dinamico_id PK,FK
        BOOLEAN activo
        TIMESTAMPTZ created_at
    }
    usuarios {
        UUID id PK
        UUID tenant_id FK
        VARCHAR_50_ username
        CHAR_8_ dni
        VARCHAR_100_ email
        VARCHAR_255_ password_hash
        VARCHAR_100_ nombres
        VARCHAR_100_ apellidos
        VARCHAR_20_ telefono
        estado_usuario_enum estado
        TIMESTAMP ultimo_login
        TIMESTAMP created_at
        TIMESTAMP updated_at
        TIMESTAMP fecha_baja
        TEXT motivo_baja
        UUID baja_por FK
        VARCHAR_20_ codigo_siagie
        UUID persona_id
        INTEGER intentos_fallidos
        TEXT bloqueado_hasta
    }
    vm_asistencia_mensual {
    }
    vm_rendimiento_seccion {
    }
    instituciones ||--o{ accesos_credencial : "tenant_id"
    credenciales_institucionales ||--o{ accesos_credencial : "tenant_id, credencial_id"
    personas ||--o{ accesos_credencial : "tenant_id, persona_id"
    usuarios ||--o{ actividades_evaluativas : "docente_id"
    evaluaciones ||--o{ actividades_evaluativas : "evaluacion_id"
    periodos_academicos ||--o{ actividades_evaluativas : "periodo_id"
    grados_secciones ||--o{ actividades_evaluativas : "seccion_id"
    instituciones ||--o{ actividades_evaluativas : "tenant_id"
    usuarios ||--o{ alertas_docentes : "docente_id"
    plazos_registro_notas ||--o{ alertas_docentes : "plazo_id"
    grados_secciones ||--o{ alertas_docentes : "seccion_id"
    instituciones ||--o{ alertas_docentes : "tenant_id"
    usuarios ||--o{ anios_lectivos : "created_by"
    instituciones ||--o{ anios_lectivos : "tenant_id"
    usuarios ||--o{ apoderados_estudiantes : "apoderado_id"
    usuarios ||--o{ apoderados_estudiantes : "created_by"
    usuarios ||--o{ apoderados_estudiantes : "estudiante_id"
    instituciones ||--o{ apoderados_estudiantes : "tenant_id"
    personas ||--o{ apoderados_estudiantes : "tenant_id, apoderado_id"
    personas ||--o{ apoderados_estudiantes : "tenant_id, estudiante_id"
    usuarios ||--o{ apoderados_estudiantes : "tenant_id, vinculado_por"
    usuarios ||--o{ apoderados_estudiantes : "vinculado_por"
    usuarios ||--o{ archivos_media : "created_by"
    instituciones ||--o{ archivos_media : "tenant_id"
    matriculas ||--o{ asistencias_alumnos : "CONSTRAINT"
    matriculas ||--o{ asistencias_alumnos : "matricula_id"
    instituciones ||--o{ asistencias_alumnos : "tenant_id"
    matriculas ||--o{ asistencias_alumnos : "tenant_id, matricula_id"
    usuarios ||--o{ asistencias_docentes_contratados : "docente_id"
    usuarios ||--o{ asistencias_docentes : "created_by"
    instituciones ||--o{ asistencias_docentes : "tenant_id"
    anios_lectivos ||--o{ asistencias_docentes : "tenant_id, anio_lectivo_id"
    carga_lectiva ||--o{ asistencias_docentes : "tenant_id, carga_lectiva_id"
    usuarios ||--o{ asistencias_docentes : "tenant_id, docente_id"
    usuarios ||--o{ asistencias_practicantes : "CONSTRAINT"
    usuarios ||--o{ asistencias_practicantes : "practicante_id"
    instituciones ||--o{ asistencias_practicantes : "tenant_id"
    usuarios ||--o{ asistencias_practicantes : "tenant_id, practicante_id"
    usuarios ||--o{ asistencias_practicantes : "tutor_docente_id"
    usuarios ||--o{ asistencias_practicantes : "tutor_guia_id"
    usuarios ||--o{ asistencias_practicantes : "validado_por"
    instituciones ||--o{ auditoria_pendiente : "tenant_id"
    usuarios ||--o{ avisos_inasistencia : "apoderado_id"
    asistencias_alumnos ||--o{ avisos_inasistencia : "asistencia_id"
    asistencias_alumnos ||--o{ avisos_inasistencia : "CONSTRAINT"
    notificaciones ||--o{ avisos_inasistencia : "notificacion_id"
    instituciones ||--o{ avisos_inasistencia : "tenant_id"
    asistencias_alumnos ||--o{ avisos_inasistencia : "tenant_id, asistencia_id"
    usuarios ||--o{ bloques_horarios : "created_by"
    instituciones ||--o{ bloques_horarios : "tenant_id"
    matriculas ||--o{ calificaciones : "CONSTRAINT"
    evaluaciones ||--o{ calificaciones : "evaluacion_id"
    matriculas ||--o{ calificaciones : "matricula_id"
    usuarios ||--o{ calificaciones : "registrado_por"
    instituciones ||--o{ calificaciones : "tenant_id"
    evaluaciones ||--o{ calificaciones : "tenant_id, evaluacion_id"
    matriculas ||--o{ calificaciones : "tenant_id, matricula_id"
    usuarios ||--o{ carga_lectiva : "created_by"
    instituciones ||--o{ carga_lectiva : "tenant_id"
    cursos ||--o{ carga_lectiva : "tenant_id, curso_id"
    usuarios ||--o{ carga_lectiva : "tenant_id, docente_id"
    grados_secciones ||--o{ carga_lectiva : "tenant_id, seccion_id"
    personas ||--o{ carnes_escolares : "CONSTRAINT"
    personas ||--o{ carnes_escolares : "CONSTRAINT"
    usuarios ||--o{ carnes_escolares : "estudiante_id"
    personas ||--o{ carnes_escolares : "estudiante_id"
    instituciones ||--o{ carnes_escolares : "tenant_id"
    personas ||--o{ carnes_escolares : "tenant_id, estudiante_id"
    usuarios ||--o{ citas_apoderados : "apoderado_id"
    personas ||--o{ citas_apoderados : "CONSTRAINT"
    usuarios ||--o{ citas_apoderados : "estudiante_id"
    personas ||--o{ citas_apoderados : "estudiante_id"
    franjas_atencion ||--o{ citas_apoderados : "franja_id"
    instituciones ||--o{ citas_apoderados : "tenant_id"
    usuarios ||--o{ competencias : "created_by"
    instituciones ||--o{ competencias : "tenant_id"
    cursos ||--o{ competencias : "tenant_id, curso_id"
    usuarios ||--o{ comunicados_cartelera : "publicado_por"
    instituciones ||--o{ comunicados_cartelera : "tenant_id"
    matriculas ||--o{ conclusiones_descriptivas : "CONSTRAINT"
    matriculas ||--o{ conclusiones_descriptivas : "matricula_id"
    periodos_academicos ||--o{ conclusiones_descriptivas : "periodo_id"
    instituciones ||--o{ conclusiones_descriptivas : "tenant_id"
    matriculas ||--o{ conclusiones_descriptivas : "tenant_id, matricula_id"
    usuarios ||--o{ configuracion_institucional : "created_by"
    instituciones ||--o{ configuracion_institucional : "tenant_id"
    usuarios ||--o{ consentimientos_datos : "created_by"
    instituciones ||--o{ consentimientos_datos : "tenant_id"
    personas ||--o{ consentimientos_datos : "tenant_id, persona_id"
    usuarios ||--o{ consentimientos_datos : "usuario_id"
    instituciones ||--o{ credenciales_institucionales : "tenant_id"
    personas ||--o{ credenciales_institucionales : "tenant_id, persona_id"
    matriculas ||--o{ cuadros_merito : "matricula_id"
    periodos_academicos ||--o{ cuadros_merito : "periodo_id"
    grados_secciones ||--o{ cuadros_merito : "seccion_id"
    usuarios ||--o{ cursos : "created_by"
    instituciones ||--o{ cursos : "tenant_id"
    usuarios ||--o{ dias_no_lectivos : "created_by"
    instituciones ||--o{ dias_no_lectivos : "tenant_id"
    anios_lectivos ||--o{ dias_no_lectivos : "tenant_id, anio_lectivo_id"
    personas ||--o{ documentos_emitidos : "CONSTRAINT"
    usuarios ||--o{ documentos_emitidos : "emitido_por"
    usuarios ||--o{ documentos_emitidos : "estudiante_id"
    personas ||--o{ documentos_emitidos : "estudiante_id"
    instituciones ||--o{ documentos_emitidos : "tenant_id"
    usuarios ||--o{ enlaces_acceso : "created_by"
    instituciones ||--o{ enlaces_acceso : "tenant_id"
    usuarios ||--o{ enlaces_acceso : "tenant_id, usuario_id"
    usuarios ||--o{ enlaces_acceso : "tenant_id,usuario_id"
    usuarios ||--o{ envios_correo : "created_by"
    notificaciones ||--o{ envios_correo : "notificacion_id"
    instituciones ||--o{ envios_correo : "tenant_id"
    notificaciones ||--o{ envios_correo : "tenant_id, notificacion_id"
    usuarios ||--o{ escalas_calificacion : "created_by"
    instituciones ||--o{ escalas_calificacion : "tenant_id"
    anios_lectivos ||--o{ escalas_calificacion : "tenant_id, anio_lectivo_id"
    usuarios ||--o{ escalas_calificacion : "tenant_id, aprobada_por"
    grados_secciones ||--o{ evaluaciones : "CONSTRAINT"
    usuarios ||--o{ evaluaciones : "docente_id"
    periodos_academicos ||--o{ evaluaciones : "periodo_id"
    grados_secciones ||--o{ evaluaciones : "seccion_id"
    instituciones ||--o{ evaluaciones : "tenant_id"
    grados_secciones ||--o{ evaluaciones : "tenant_id, seccion_id"
    expedientes_mesa_partes ||--o{ expedientes_adjuntos : "expediente_id"
    instituciones ||--o{ expedientes_adjuntos : "tenant_id"
    instituciones ||--o{ expedientes_correlativos : "tenant_id"
    instituciones ||--o{ expedientes_mesa_partes : "tenant_id"
    usuarios ||--o{ expedientes_mesa_partes : "usuario_id"
    expedientes_mesa_partes ||--o{ expedientes_movimientos : "expediente_id"
    usuarios ||--o{ expedientes_movimientos : "usuario_id"
    usuarios ||--o{ exportaciones_siagie : "cargada_por"
    usuarios ||--o{ exportaciones_siagie : "generado_por"
    periodos_academicos ||--o{ exportaciones_siagie : "periodo_id"
    grados_secciones ||--o{ exportaciones_siagie : "seccion_id"
    instituciones ||--o{ exportaciones_siagie : "tenant_id"
    instituciones ||--o{ fichas_apoderados_verificados : "tenant_id"
    personas ||--o{ fichas_apoderados_verificados : "tenant_id, estudiante_id"
    personas ||--o{ fichas_apoderados_verificados : "tenant_id,estudiante_id"
    usuarios ||--o{ franjas_atencion : "docente_id"
    instituciones ||--o{ franjas_atencion : "tenant_id"
    gradebooks ||--o{ grade_audit_history : "tenant_id, book_id"
    usuarios ||--o{ grados_secciones : "created_by"
    instituciones ||--o{ grados_secciones : "tenant_id"
    anios_lectivos ||--o{ grados_secciones : "tenant_id, anio_lectivo_id"
    sedes ||--o{ grados_secciones : "tenant_id, sede_id"
    usuarios ||--o{ grados_secciones : "tenant_id, tutor_id"
    usuarios ||--o{ grados_secciones : "tutor_id"
    usuarios ||--o{ horarios_clase : "created_by"
    instituciones ||--o{ horarios_clase : "tenant_id"
    anios_lectivos ||--o{ horarios_clase : "tenant_id, anio_lectivo_id"
    grados_secciones ||--o{ horarios_clase : "tenant_id, anio_lectivo_id, seccion_id"
    bloques_horarios ||--o{ horarios_clase : "tenant_id, bloque_id"
    cursos ||--o{ horarios_clase : "tenant_id, curso_id"
    usuarios ||--o{ horarios_clase : "tenant_id, docente_id"
    anios_lectivos ||--o{ importaciones_nomina : "anio_lectivo_id"
    usuarios ||--o{ importaciones_nomina : "importado_por"
    instituciones ||--o{ importaciones_nomina : "tenant_id"
    usuarios ||--o{ importaciones_notas : "docente_id"
    periodos_academicos ||--o{ importaciones_notas : "periodo_id"
    grados_secciones ||--o{ importaciones_notas : "seccion_id"
    instituciones ||--o{ importaciones_notas : "tenant_id"
    usuarios ||--o{ integraciones_redes : "conectada_por"
    instituciones ||--o{ integraciones_redes : "tenant_id"
    usuarios ||--o{ invitaciones_apoderado : "apoderado_id"
    personas ||--o{ invitaciones_apoderado : "apoderado_id"
    personas ||--o{ invitaciones_apoderado : "CONSTRAINT"
    usuarios ||--o{ invitaciones_apoderado : "creada_por"
    usuarios ||--o{ invitaciones_apoderado : "estudiante_id"
    personas ||--o{ invitaciones_apoderado : "estudiante_id"
    instituciones ||--o{ invitaciones_apoderado : "tenant_id"
    instituciones ||--o{ logs_auditoria : "tenant_id"
    usuarios ||--o{ logs_auditoria : "usuario_id"
    anios_lectivos ||--o{ matriculas : "anio_lectivo_id"
    usuarios ||--o{ matriculas : "created_by"
    usuarios ||--o{ matriculas : "estudiante_id"
    grados_secciones ||--o{ matriculas : "seccion_id"
    instituciones ||--o{ matriculas : "tenant_id"
    anios_lectivos ||--o{ matriculas : "tenant_id, anio_lectivo_id"
    grados_secciones ||--o{ matriculas : "tenant_id, anio_lectivo_id, seccion_id"
    personas ||--o{ matriculas : "tenant_id, estudiante_id"
    noticias ||--o{ noticias_galeria : "CONSTRAINT"
    noticias ||--o{ noticias_galeria : "noticia_id"
    instituciones ||--o{ noticias_galeria : "tenant_id"
    noticias ||--o{ noticias_galeria : "tenant_id, noticia_id"
    usuarios ||--o{ noticias : "aprobada_por"
    usuarios ||--o{ noticias : "autor_id"
    instituciones ||--o{ noticias : "tenant_id"
    usuarios ||--o{ notificaciones : "CONSTRAINT"
    usuarios ||--o{ notificaciones : "created_by"
    instituciones ||--o{ notificaciones : "tenant_id"
    usuarios ||--o{ notificaciones : "tenant_id, usuario_id"
    usuarios ||--o{ notificaciones : "usuario_id"
    instituciones ||--o{ operaciones_tenant : "tenant_id"
    usuarios ||--o{ perfiles_docentes : "created_by"
    instituciones ||--o{ perfiles_docentes : "tenant_id"
    usuarios ||--o{ perfiles_docentes : "tenant_id, usuario_id"
    anios_lectivos ||--o{ periodos_academicos : "anio_lectivo_id"
    usuarios ||--o{ periodos_academicos : "cerrado_por"
    usuarios ||--o{ periodos_academicos : "created_by"
    instituciones ||--o{ periodos_academicos : "tenant_id"
    anios_lectivos ||--o{ periodos_academicos : "tenant_id, anio_lectivo_id"
    usuarios ||--o{ periodos_academicos : "tenant_id, cerrado_por"
    instituciones ||--o{ permisos_dinamicos : "tenant_id"
    usuarios ||--o{ personas : "CONSTRAINT"
    usuarios ||--o{ personas : "created_by"
    instituciones ||--o{ personas : "tenant_id"
    usuarios ||--o{ plan_estudios : "created_by"
    instituciones ||--o{ plan_estudios : "tenant_id"
    anios_lectivos ||--o{ plan_estudios : "tenant_id, anio_lectivo_id"
    cursos ||--o{ plan_estudios : "tenant_id, curso_id"
    usuarios ||--o{ plazos_registro_notas : "creado_por"
    evaluaciones ||--o{ plazos_registro_notas : "evaluacion_id"
    periodos_academicos ||--o{ plazos_registro_notas : "periodo_id"
    instituciones ||--o{ plazos_registro_notas : "tenant_id"
    usuarios ||--o{ preferencias_notificacion : "created_by"
    instituciones ||--o{ preferencias_notificacion : "tenant_id"
    usuarios ||--o{ preferencias_notificacion : "tenant_id, usuario_id"
    usuarios ||--o{ preferencias_notificacion : "usuario_id"
    usuarios ||--o{ preferencias_usuario : "created_by"
    instituciones ||--o{ preferencias_usuario : "tenant_id"
    usuarios ||--o{ preferencias_usuario : "tenant_id, usuario_id"
    usuarios ||--o{ rangos_escala : "created_by"
    instituciones ||--o{ rangos_escala : "tenant_id"
    escalas_calificacion ||--o{ rangos_escala : "tenant_id, escala_id"
    roles_dinamicos ||--o{ rol_dinamico_permisos : "rol_dinamico_id"
    instituciones ||--o{ rol_dinamico_permisos : "tenant_id"
    usuarios ||--o{ rol_permisos_core : "created_by"
    permisos_core ||--o{ rol_permisos_core : "permiso_codigo"
    roles ||--o{ rol_permisos_core : "rol_id"
    instituciones ||--o{ rol_permisos_core : "tenant_id"
    instituciones ||--o{ roles_dinamicos : "tenant_id"
    usuarios ||--o{ sedes : "created_by"
    instituciones ||--o{ sedes : "tenant_id"
    usuarios ||--o{ sesiones_usuario : "created_by"
    instituciones ||--o{ sesiones_usuario : "tenant_id"
    usuarios ||--o{ sesiones_usuario : "tenant_id, usuario_id"
    usuarios ||--o{ sesiones_usuario : "tenant_id, usuario_id"
    usuarios ||--o{ solicitudes_certificado : "aprobado_por"
    personas ||--o{ solicitudes_certificado : "CONSTRAINT"
    documentos_emitidos ||--o{ solicitudes_certificado : "documento_id"
    usuarios ||--o{ solicitudes_certificado : "estudiante_id"
    personas ||--o{ solicitudes_certificado : "estudiante_id"
    usuarios ||--o{ solicitudes_certificado : "solicitante_usuario_id"
    instituciones ||--o{ solicitudes_certificado : "tenant_id"
    instituciones ||--o{ tenant_config_operativa : "tenant_id"
    usuarios ||--o{ tenant_config_operativa : "tenant_id, created_by"
    usuarios ||--o{ tenant_config_operativa : "tenant_id,created_by"
    roles_dinamicos ||--o{ usuario_roles_dinamicos : "rol_dinamico_id"
    instituciones ||--o{ usuario_roles_dinamicos : "tenant_id"
    usuarios ||--o{ usuario_roles_dinamicos : "usuario_id"
    usuarios ||--o{ usuario_roles : "created_by"
    instituciones ||--o{ usuario_roles : "PRIMARY"
    roles ||--o{ usuario_roles : "rol_id"
    instituciones ||--o{ usuario_roles : "tenant_id"
    usuarios ||--o{ usuario_roles : "tenant_id, usuario_id"
    usuarios ||--o{ usuario_roles : "usuario_id"
    usuarios ||--o{ usuarios : "baja_por"
    usuarios ||--o{ usuarios : "CONSTRAINT"
    usuarios ||--o{ usuarios : "CONSTRAINT"
    usuarios ||--o{ usuarios : "created_by"
    instituciones ||--o{ usuarios : "tenant_id"
    usuarios ||--o{ usuarios : "tenant_id, baja_por"
    personas ||--o{ usuarios : "tenant_id, persona_id"
```

---

## 2. Resumen de Tablas

| Tabla | Columnas | FKs | Índices | RLS | Archivo fuente | Descripción |
| :--- | :---: | :---: | :---: | :---: | :--- | :--- |
| `accesos_credencial` | 10 | 1 | 2 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `actividades_evaluativas` | 17 | 5 | 5 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` | — |
| `alertas_docentes` | 10 | 4 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` | — |
| `anios_lectivos` | 9 | 2 | 4 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `apoderados_estudiantes` | 11 | 5 | 9 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `archivos_media` | 11 | 2 | 2 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `asistencias_alumnos` | 11 | 2 | 10 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `asistencias_docentes` | 18 | 2 | 8 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `asistencias_docentes_contratados` | 6 | 1 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `asistencias_practicantes` | 20 | 5 | 6 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `auditoria_pendiente` | 7 | 1 | 1 | — | `database/d1/migrations/core/0005_auditoria_pendiente_y_escalas.sql` | — |
| `avisos_inasistencia` | 8 | 4 | 3 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `banco_conclusiones_cneb` | 5 | 0 | 0 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `bloques_horarios` | 13 | 2 | 2 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `calificaciones` | 12 | 4 | 8 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` | — |
| `carga_lectiva` | 10 | 2 | 8 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `carnes_escolares` | 9 | 2 | 6 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `citas_apoderados` | 11 | 5 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` | — |
| `competencias` | 9 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `comunicados_cartelera` | 9 | 2 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `conclusiones_descriptivas` | 9 | 3 | 3 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `configuracion_institucional` | 10 | 2 | 0 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `consentimientos_datos` | 11 | 3 | 7 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `credenciales_institucionales` | 13 | 1 | 4 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `cuadros_merito` | 6 | 3 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `cursos` | 13 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `dias_no_lectivos` | 9 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `documentos_emitidos` | 11 | 4 | 7 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `enlaces_acceso` | 10 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `envios_correo` | 11 | 2 | 9 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `escalas_calificacion` | 11 | 2 | 4 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `evaluaciones` | 11 | 4 | 3 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `expedientes_adjuntos` | 7 | 1 | 2 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `expedientes_correlativos` | 3 | 1 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `expedientes_mesa_partes` | 18 | 2 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `expedientes_movimientos` | 9 | 2 | 2 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `exportaciones_siagie` | 11 | 5 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `fichas_apoderados_verificados` | 9 | 1 | 4 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `franjas_atencion` | 7 | 2 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` | — |
| `grade_audit_history` | 9 | 0 | 4 | ✅ | `backend/squad_3_calificaciones/migrations/001_grades.sql` | — |
| `gradebooks` | 7 | 0 | 4 | ✅ | `backend/squad_3_calificaciones/migrations/001_grades.sql` | — |
| `grados_secciones` | 12 | 3 | 2 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `horarios_clase` | 14 | 2 | 8 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `importaciones_nomina` | 12 | 3 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `importaciones_notas` | 13 | 4 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` | — |
| `instituciones` | 14 | 0 | 2 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `integraciones_redes` | 10 | 2 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `invitaciones_apoderado` | 10 | 5 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `logs_auditoria` | 15 | 2 | 26 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `logs_auditoria_v2` | 15 | 0 | 0 | — | `database/d1/migrations/audit/0003_logs_auditoria_autoincrement.sql` | — |
| `matriculas` | 12 | 5 | 9 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` | — |
| `metricas_impacto_ssu` | 6 | 0 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` | — |
| `noticias` | 21 | 3 | 5 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `noticias_galeria` | 8 | 2 | 1 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `notificaciones` | 13 | 4 | 7 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `operaciones_tenant` | 8 | 1 | 2 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `perfiles_docentes` | 12 | 2 | 2 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `periodos_academicos` | 14 | 3 | 2 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `permisos_core` | 2 | 0 | 0 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `permisos_dinamicos` | 10 | 1 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `personas` | 21 | 2 | 6 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `plan_estudios` | 10 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `plazos_registro_notas` | 9 | 4 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` | — |
| `preferencias_notificacion` | 8 | 2 | 2 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `preferencias_usuario` | 6 | 2 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | Preferencias personales de interfaz de cada usuario (SDD-2026-032). |
| `rangos_escala` | 10 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `rol_dinamico_permisos` | 5 | 2 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `rol_permisos_core` | 5 | 4 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `roles` | 5 | 0 | 0 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `roles_dinamicos` | 11 | 1 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `rs_asistencia_mensual` | 12 | 0 | 0 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `rs_rendimiento_seccion` | 10 | 0 | 0 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `sedes` | 8 | 2 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `sesiones_usuario` | 13 | 2 | 4 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `solicitudes_certificado` | 17 | 6 | 5 | ✅ | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` | — |
| `squad3_grade_audit_history` | 9 | 0 | 2 | — | `database/d1/migrations/audit/0001_esquema.sql` | — |
| `squad3_gradebooks` | 7 | 0 | 2 | — | `database/d1/migrations/core/0001_esquema.sql` | — |
| `tenant_config_operativa` | 8 | 1 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `usuario_roles` | 10 | 5 | 4 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `usuario_roles_dinamicos` | 5 | 3 | 0 | ✅ | `database/d1/migrations/core/0001_esquema.sql` | — |
| `usuarios` | 27 | 4 | 17 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` | — |
| `vm_asistencia_mensual` | 0 | 0 | 2 | — | `database/migrations/20261122000100_s2_s5_cierre_brechas.sql` | — |
| `vm_rendimiento_seccion` | 0 | 0 | 4 | — | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` | — |

---

## 3. Matriz Completa de Relaciones (FK)

| Tabla Origen | Columna FK | Tabla Destino | Columna Destino | Fuente |
| :--- | :--- | :--- | :--- | :--- |
| `accesos_credencial` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `accesos_credencial` | `tenant_id, credencial_id` | `credenciales_institucionales` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `accesos_credencial` | `tenant_id, persona_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `actividades_evaluativas` | `docente_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `actividades_evaluativas` | `evaluacion_id` | `evaluaciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `actividades_evaluativas` | `periodo_id` | `periodos_academicos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `actividades_evaluativas` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `actividades_evaluativas` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `alertas_docentes` | `docente_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `alertas_docentes` | `plazo_id` | `plazos_registro_notas` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `alertas_docentes` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `alertas_docentes` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `anios_lectivos` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `anios_lectivos` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `apoderados_estudiantes` | `apoderado_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `apoderados_estudiantes` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `apoderados_estudiantes` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `apoderados_estudiantes` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `apoderados_estudiantes` | `tenant_id, apoderado_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `apoderados_estudiantes` | `tenant_id, estudiante_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `apoderados_estudiantes` | `tenant_id, vinculado_por` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `apoderados_estudiantes` | `vinculado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `archivos_media` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `archivos_media` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_alumnos` | `CONSTRAINT` | `matriculas` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `asistencias_alumnos` | `matricula_id` | `matriculas` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `asistencias_alumnos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_alumnos` | `tenant_id, matricula_id` | `matriculas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_docentes_contratados` | `docente_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `asistencias_docentes` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_docentes` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_docentes` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_docentes` | `tenant_id, carga_lectiva_id` | `carga_lectiva` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_docentes` | `tenant_id, docente_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_practicantes` | `CONSTRAINT` | `usuarios` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `asistencias_practicantes` | `practicante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `asistencias_practicantes` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_practicantes` | `tenant_id, practicante_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_practicantes` | `tutor_docente_id` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `asistencias_practicantes` | `tutor_guia_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `asistencias_practicantes` | `validado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `auditoria_pendiente` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0005_auditoria_pendiente_y_escalas.sql` |
| `avisos_inasistencia` | `apoderado_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `avisos_inasistencia` | `asistencia_id` | `asistencias_alumnos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `avisos_inasistencia` | `CONSTRAINT` | `asistencias_alumnos` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `avisos_inasistencia` | `notificacion_id` | `notificaciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `avisos_inasistencia` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `avisos_inasistencia` | `tenant_id, asistencia_id` | `asistencias_alumnos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `bloques_horarios` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `bloques_horarios` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `CONSTRAINT` | `matriculas` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `calificaciones` | `evaluacion_id` | `evaluaciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `matricula_id` | `matriculas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `registrado_por` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `tenant_id, evaluacion_id` | `evaluaciones` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `calificaciones` | `tenant_id, matricula_id` | `matriculas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carga_lectiva` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carga_lectiva` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carga_lectiva` | `tenant_id, curso_id` | `cursos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carga_lectiva` | `tenant_id, docente_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carga_lectiva` | `tenant_id, seccion_id` | `grados_secciones` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carnes_escolares` | `CONSTRAINT` | `personas` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `carnes_escolares` | `CONSTRAINT` | `personas` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `carnes_escolares` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `carnes_escolares` | `estudiante_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carnes_escolares` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `carnes_escolares` | `tenant_id, estudiante_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `citas_apoderados` | `apoderado_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `citas_apoderados` | `CONSTRAINT` | `personas` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `citas_apoderados` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `citas_apoderados` | `estudiante_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `citas_apoderados` | `franja_id` | `franjas_atencion` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `citas_apoderados` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `competencias` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `competencias` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `competencias` | `tenant_id, curso_id` | `cursos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `comunicados_cartelera` | `publicado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `comunicados_cartelera` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `conclusiones_descriptivas` | `CONSTRAINT` | `matriculas` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `conclusiones_descriptivas` | `matricula_id` | `matriculas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `conclusiones_descriptivas` | `periodo_id` | `periodos_academicos` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `conclusiones_descriptivas` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `conclusiones_descriptivas` | `tenant_id, matricula_id` | `matriculas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `configuracion_institucional` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `configuracion_institucional` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `consentimientos_datos` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `consentimientos_datos` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `consentimientos_datos` | `tenant_id, persona_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `consentimientos_datos` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `credenciales_institucionales` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `credenciales_institucionales` | `tenant_id, persona_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `cuadros_merito` | `matricula_id` | `matriculas` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `cuadros_merito` | `periodo_id` | `periodos_academicos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `cuadros_merito` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `cursos` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `cursos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `dias_no_lectivos` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `dias_no_lectivos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `dias_no_lectivos` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `documentos_emitidos` | `CONSTRAINT` | `personas` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `documentos_emitidos` | `emitido_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `documentos_emitidos` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `documentos_emitidos` | `estudiante_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `documentos_emitidos` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `enlaces_acceso` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `enlaces_acceso` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `enlaces_acceso` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `enlaces_acceso` | `tenant_id,usuario_id` | `usuarios` | `tenant_id,id` | `database/migrations/20261023182000_s1_acceso_y_notificaciones.sql` |
| `envios_correo` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `envios_correo` | `notificacion_id` | `notificaciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `envios_correo` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `envios_correo` | `tenant_id, notificacion_id` | `notificaciones` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `escalas_calificacion` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `escalas_calificacion` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `escalas_calificacion` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `escalas_calificacion` | `tenant_id, aprobada_por` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `evaluaciones` | `CONSTRAINT` | `grados_secciones` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `evaluaciones` | `docente_id` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `evaluaciones` | `periodo_id` | `periodos_academicos` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `evaluaciones` | `seccion_id` | `grados_secciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `evaluaciones` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `evaluaciones` | `tenant_id, seccion_id` | `grados_secciones` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `expedientes_adjuntos` | `expediente_id` | `expedientes_mesa_partes` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `expedientes_adjuntos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `expedientes_correlativos` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `expedientes_mesa_partes` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `expedientes_mesa_partes` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `expedientes_movimientos` | `expediente_id` | `expedientes_mesa_partes` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `expedientes_movimientos` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `exportaciones_siagie` | `cargada_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `exportaciones_siagie` | `generado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `exportaciones_siagie` | `periodo_id` | `periodos_academicos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `exportaciones_siagie` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `exportaciones_siagie` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `fichas_apoderados_verificados` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `fichas_apoderados_verificados` | `tenant_id, estudiante_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `fichas_apoderados_verificados` | `tenant_id,estudiante_id` | `personas` | `tenant_id,id` | `database/migrations/20261103000200_s5_fuente_ficha_apoderados.sql` |
| `franjas_atencion` | `docente_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `franjas_atencion` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` |
| `grade_audit_history` | `tenant_id, book_id` | `gradebooks` | `tenant_id, id` | `backend/squad_3_calificaciones/migrations/001_grades.sql` |
| `grados_secciones` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `grados_secciones` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `grados_secciones` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `grados_secciones` | `tenant_id, sede_id` | `sedes` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `grados_secciones` | `tenant_id, tutor_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `grados_secciones` | `tutor_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `horarios_clase` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id, anio_lectivo_id, seccion_id` | `grados_secciones` | `tenant_id, anio_lectivo_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id, bloque_id` | `bloques_horarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id, curso_id` | `cursos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `horarios_clase` | `tenant_id, docente_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `importaciones_nomina` | `anio_lectivo_id` | `anios_lectivos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `importaciones_nomina` | `importado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `importaciones_nomina` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `importaciones_notas` | `docente_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `importaciones_notas` | `periodo_id` | `periodos_academicos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `importaciones_notas` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `importaciones_notas` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `integraciones_redes` | `conectada_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `integraciones_redes` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `invitaciones_apoderado` | `apoderado_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `invitaciones_apoderado` | `apoderado_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `invitaciones_apoderado` | `CONSTRAINT` | `personas` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `invitaciones_apoderado` | `creada_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `invitaciones_apoderado` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `invitaciones_apoderado` | `estudiante_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `invitaciones_apoderado` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `logs_auditoria` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `logs_auditoria` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `matriculas` | `anio_lectivo_id` | `anios_lectivos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `matriculas` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `matriculas` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `matriculas` | `seccion_id` | `grados_secciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `matriculas` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` |
| `matriculas` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `matriculas` | `tenant_id, anio_lectivo_id, seccion_id` | `grados_secciones` | `tenant_id, anio_lectivo_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `matriculas` | `tenant_id, estudiante_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `noticias_galeria` | `CONSTRAINT` | `noticias` | `tenant_id, id` | `database/migrations/20261122000300_s1_tenant_rls_tablas_heredadas.sql` |
| `noticias_galeria` | `noticia_id` | `noticias` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `noticias_galeria` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `noticias_galeria` | `tenant_id, noticia_id` | `noticias` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `noticias` | `aprobada_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `noticias` | `autor_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `noticias` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `notificaciones` | `CONSTRAINT` | `usuarios` | `tenant_id,id` | `database/migrations/20261023182000_s1_acceso_y_notificaciones.sql` |
| `notificaciones` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `notificaciones` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `notificaciones` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `notificaciones` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `operaciones_tenant` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `perfiles_docentes` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `perfiles_docentes` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `perfiles_docentes` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `periodos_academicos` | `anio_lectivo_id` | `anios_lectivos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `periodos_academicos` | `cerrado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `periodos_academicos` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `periodos_academicos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `periodos_academicos` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `periodos_academicos` | `tenant_id, cerrado_por` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `permisos_dinamicos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `personas` | `CONSTRAINT` | `usuarios` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `personas` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `personas` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `plan_estudios` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `plan_estudios` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `plan_estudios` | `tenant_id, anio_lectivo_id` | `anios_lectivos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `plan_estudios` | `tenant_id, curso_id` | `cursos` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `plazos_registro_notas` | `creado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `plazos_registro_notas` | `evaluacion_id` | `evaluaciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `plazos_registro_notas` | `periodo_id` | `periodos_academicos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `plazos_registro_notas` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` |
| `preferencias_notificacion` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `preferencias_notificacion` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `preferencias_notificacion` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `preferencias_notificacion` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `preferencias_usuario` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `preferencias_usuario` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `preferencias_usuario` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rangos_escala` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rangos_escala` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rangos_escala` | `tenant_id, escala_id` | `escalas_calificacion` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_dinamico_permisos` | `rol_dinamico_id` | `roles_dinamicos` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_dinamico_permisos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_permisos_core` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_permisos_core` | `permiso_codigo` | `permisos_core` | `codigo` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_permisos_core` | `rol_id` | `roles` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `rol_permisos_core` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `roles_dinamicos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sedes` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sedes` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sesiones_usuario` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sesiones_usuario` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sesiones_usuario` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `sesiones_usuario` | `tenant_id, usuario_id` | `usuarios` | `tenant_id,id` | `database/migrations/20261023182000_s1_acceso_y_notificaciones.sql` |
| `solicitudes_certificado` | `aprobado_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `solicitudes_certificado` | `CONSTRAINT` | `personas` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `solicitudes_certificado` | `documento_id` | `documentos_emitidos` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `solicitudes_certificado` | `estudiante_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `solicitudes_certificado` | `estudiante_id` | `personas` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `solicitudes_certificado` | `solicitante_usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `solicitudes_certificado` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` |
| `tenant_config_operativa` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `tenant_config_operativa` | `tenant_id, created_by` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `tenant_config_operativa` | `tenant_id,created_by` | `usuarios` | `tenant_id,id` | `database/migrations/20261103000400_s6_plano_control.sql` |
| `usuario_roles_dinamicos` | `rol_dinamico_id` | `roles_dinamicos` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles_dinamicos` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles_dinamicos` | `usuario_id` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles` | `PRIMARY` | `instituciones` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `usuario_roles` | `rol_id` | `roles` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `usuario_roles` | `tenant_id` | `instituciones` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles` | `tenant_id, usuario_id` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuario_roles` | `usuario_id` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `usuarios` | `baja_por` | `usuarios` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `usuarios` | `CONSTRAINT` | `usuarios` | `id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `usuarios` | `CONSTRAINT` | `usuarios` | `tenant_id, id` | `database/migrations/20261022010100_s1_nucleo_identidad.sql` |
| `usuarios` | `created_by` | `usuarios` | `id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuarios` | `tenant_id` | `instituciones` | `id` | `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` |
| `usuarios` | `tenant_id, baja_por` | `usuarios` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |
| `usuarios` | `tenant_id, persona_id` | `personas` | `tenant_id, id` | `database/d1/migrations/core/0001_esquema.sql` |

---

## 4. Detalle por Tabla (Diccionario de Datos)

### `accesos_credencial`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_accesos_credencial_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `credencial_id` | `UUID` | NOT NULL | — | — |
| `persona_id` | `UUID` | NOT NULL | — | — |
| `estamento` | `CHAR(3)` | NOT NULL | — | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `hora_registro` | `TIME` | NOT NULL | — | — |
| `origen` | `VARCHAR(20)` | NOT NULL | — | — |
| `registrado_por` | `UUID` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |

**Índices:** `idx_accesos_credencial_tenant_fecha` (tenant_id) · `idx_accesos_credencial_tenant_fecha` (tenant_id)

### `actividades_evaluativas`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` · **RLS:** Activo (p_actividades_privacidad_select, p_actividades_privacidad_insert, p_actividades_privacidad_update, p_actividades_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `evaluacion_id` | `UUID` | UNIQUE, NOT NULL | `evaluaciones.id` | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `tipo` | `VARCHAR(12)` | NOT NULL | — | — |
| `titulo` | `VARCHAR(150)` | NOT NULL | — | — |
| `descripcion` | `TEXT` | NULL | — | — |
| `competencia` | `VARCHAR(150)` | NOT NULL | — | — |
| `fecha_programada` | `TIMESTAMP` | NOT NULL | — | — |
| `adjunto_url` | `TEXT` | NULL | — | — |
| `estado` | `VARCHAR(12)` | NULL | — | — |
| `motivo_anulacion` | `TEXT` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |

**Índices:** `idx_actividades_calendario` (seccion_id) · `idx_actividades_calendario` (seccion_id) · `idx_actividades_calendario` (seccion_id) · `idx_actividades_calendario` (seccion_id) · `idx_actividades_calendario` (seccion_id)

### `alertas_docentes`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `plazo_id` | `UUID` | NOT NULL | `plazos_registro_notas.id` | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `nivel` | `VARCHAR(16)` | NOT NULL | — | — |
| `avance_porcentaje` | `NUMERIC(5,2)` | NOT NULL | — | — |
| `emitida_en` | `TIMESTAMP` | NULL | — | — |
| `cerrada_en` | `TIMESTAMP` | NULL | — | — |

**Índices:** `idx_alertas_docente` (docente_id) · `idx_alertas_docente` (docente_id) · `idx_alertas_docente` (docente_id) · `idx_alertas_docente` (docente_id) · `idx_alertas_docente` (docente_id)

### `anios_lectivos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio` | `INT` | NOT NULL | — | — |
| `fecha_inicio` | `DATE` | NOT NULL | — | — |
| `fecha_fin` | `DATE` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_anios_lectivos_tenant` (tenant_id) · `uq_anios_lectivos_activo` (tenant_id, UNIQUE) · `uq_anios_lectivos_activo` (tenant_id, UNIQUE) · `idx_anios_lectivos_tenant` (tenant_id)

### `apoderados_estudiantes`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** Activo (p_apoderados_est_privacidad_select, p_apoderados_est_privacidad_insert, p_apoderados_est_privacidad_update, p_apoderados_est_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `apoderado_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `parentesco` | `VARCHAR(20)` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NULL | — | — |
| `vinculado_por` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `confirmado_en` | `TIMESTAMPTZ` | NULL | — | — |

**Índices:** `idx_apoderados_estudiante` (estudiante_id) · `idx_apoderados_est_apoderado_activo` (apoderado_id) · `idx_apoderados_estudiante` (estudiante_id) · `idx_apoderados_estudiantes_tenant` (tenant_id) · `idx_apoderados_estudiante` (estudiante_id) · `idx_apoderados_estudiante` (estudiante_id) · `idx_apoderados_estudiantes_tenant` (tenant_id) · `idx_apoderados_est_apoderado_activo` (apoderado_id) · `idx_apoderados_estudiante` (estudiante_id)

### `archivos_media`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_archivos_media_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `categoria` | `VARCHAR(20)` | NOT NULL | — | — |
| `nombre_archivo` | `VARCHAR(140)` | NOT NULL | — | — |
| `clave_storage` | `TEXT` | NOT NULL | — | — |
| `url_publica` | `TEXT` | NOT NULL | — | — |
| `mime_type` | `VARCHAR(30)` | NOT NULL | — | — |
| `tamano_bytes` | `INTEGER` | NOT NULL | — | — |
| `texto_alternativo` | `VARCHAR(200)` | NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_archivos_media_tenant` (tenant_id) · `idx_archivos_media_tenant` (tenant_id)

### `asistencias_alumnos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** Activo (p_asistencias_alumnos_privacidad_select, p_asistencias_alumnos_privacidad_insert, p_asistencias_alumnos_privacidad_update, p_asistencias_alumnos_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `matricula_id` | `UUID` | NOT NULL | `matriculas.id` | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `hora_registro` | `TIME` | NOT NULL | — | — |
| `estado` | `estado_asistencia_enum` | NOT NULL | — | — |
| `origen` | `origen_asistencia_enum` | NOT NULL | — | — |
| `justificada` | `BOOLEAN` | NULL | — | — |
| `observacion` | `TEXT` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_asistencias_alumnos_matricula_tenant` | NULL | `matriculas.tenant_id, id` | — |

**Índices:** `idx_asistencias_fecha_estado` (fecha) · `idx_asistencia_est_tenant_fecha_matricula` (tenant_id) · `idx_asistencias_alumnos_tenant` (tenant_id) · `idx_asistencias_alumnos_tenant_fecha` (tenant_id) · `idx_asistencias_fecha` (fecha) · `idx_asistencias_fecha` (fecha) · `idx_asistencias_fecha` (fecha) · `idx_asistencias_alumnos_tenant_fecha` (tenant_id) · `idx_asistencia_est_tenant_fecha_matricula` (tenant_id) · `idx_asistencias_fecha_estado` (fecha)

### `asistencias_docentes`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_asistencias_docentes_tenant, p_asistencias_docentes_privacidad_select, p_asistencias_docentes_privacidad_insert, p_asistencias_docentes_privacidad_update)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | — | — |
| `carga_lectiva_id` | `UUID` | NULL | — | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `bloque` | `SMALLINT` | NOT NULL | — | — |
| `hora_programada_inicio` | `TIME` | NOT NULL | — | — |
| `hora_programada_fin` | `TIME` | NOT NULL | — | — |
| `hora_ingreso` | `TIME` | NULL | — | — |
| `hora_salida` | `TIME` | NULL | — | — |
| `horas_dictadas` | `NUMERIC(4,2)` | NOT NULL | — | — |
| `estado` | `VARCHAR(12)` | NOT NULL | — | — |
| `motivo` | `TEXT` | NULL | — | — |
| `fecha_reprogramada` | `DATE` | NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_asist_docentes_docente` (tenant_id) · `idx_asist_docentes_estado` (tenant_id) · `idx_asist_docentes_fecha` (tenant_id) · `idx_asist_docentes_tenant` (tenant_id) · `idx_asist_docentes_tenant` (tenant_id) · `idx_asist_docentes_fecha` (tenant_id) · `idx_asist_docentes_docente` (tenant_id) · `idx_asist_docentes_estado` (tenant_id)

### `asistencias_docentes_contratados`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `horas_dictadas` | `NUMERIC(3,1)` | NOT NULL | — | — |
| `tema_sesion` | `VARCHAR(200)` | NULL | — | — |
| `es_reprogramacion` | `BOOLEAN` | NULL | — | — |

### `asistencias_practicantes`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `practicante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `hora_entrada` | `TIME` | NOT NULL | — | — |
| `hora_salida` | `TIME` | NULL | — | — |
| `horas_computadas` | `NUMERIC(4,2)` | NULL | — | — |
| `actividad_descripcion` | `TEXT` | NULL | — | — |
| `validado_tutor` | `BOOLEAN` | NULL | — | — |
| `tutor_guia_id` | `UUID` | NULL | `usuarios.id` | — |
| `estado_validacion` | `VARCHAR(10)` | NULL | — | — |
| `comentario_tutor` | `TEXT` | NULL | — | — |
| `validado_por` | `UUID` | NULL | `usuarios.id` | — |
| `validado_en` | `TIMESTAMP` | NULL | — | — |
| `tutor_docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `hora_ingreso` | `TIME` | NOT NULL | — | — |
| `validado_por_tutor` | `BOOLEAN` | NULL | — | — |
| `observaciones` | `TEXT` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_asistencias_practicantes_practicante_tenant` | NULL | `usuarios.tenant_id, id` | — |

**Índices:** `idx_practicantes_pendientes` (tutor_docente_id) · `idx_asistencias_practicantes_tenant` (tenant_id) · `idx_practicantes_pendientes` (tutor_docente_id) · `idx_practicantes_pendientes` (tutor_docente_id) · `idx_practicantes_pendientes` (tutor_docente_id) · `idx_practicantes_pendientes` (tutor_docente_id)

### `auditoria_pendiente`
- **Fuente:** `database/d1/migrations/core/0005_auditoria_pendiente_y_escalas.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | PK, NOT NULL | — | — |
| `tenant_id` | `TEXT` | NOT NULL | `instituciones.id` | — |
| `evento` | `TEXT` | NOT NULL | — | — |
| `momento` | `TEXT` | NOT NULL | — | — |
| `reclamado_hasta` | `TEXT` | NULL | — | — |
| `intentos` | `INTEGER` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |

**Índices:** `idx_auditoria_pendiente_tenant` (tenant_id)

### `avisos_inasistencia`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `asistencia_id` | `UUID` | NOT NULL | `asistencias_alumnos.id` | — |
| `apoderado_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `tipo` | `VARCHAR(12)` | NOT NULL | — | — |
| `notificacion_id` | `UUID` | NULL | `notificaciones.id` | — |
| `enviado_en` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_avisos_inasistencia_asistencia_tenant` | NULL | `asistencias_alumnos.tenant_id, id` | — |

**Índices:** `idx_avisos_inasistencia_notificacion` (notificacion_id) · `idx_avisos_inasistencia_tenant` (tenant_id) · `idx_avisos_inasistencia_notificacion` (notificacion_id)

### `banco_conclusiones_cneb`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `SERIAL` | PK, NOT NULL | — | — |
| `area_curricular` | `VARCHAR(50)` | NOT NULL | — | — |
| `competencia` | `VARCHAR(150)` | NOT NULL | — | — |
| `nivel_logro` | `nivel_logro_cneb_enum` | NOT NULL | — | — |
| `texto_plantilla` | `TEXT` | NOT NULL | — | — |

### `bloques_horarios`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_bloques_horarios_tenant, p_bloques_horarios_privacidad_select, p_bloques_horarios_privacidad_insert, p_bloques_horarios_privacidad_update, p_bloques_horarios_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `nivel` | `VARCHAR(10)` | NOT NULL | — | — |
| `turno` | `VARCHAR(10)` | NOT NULL | — | — |
| `numero` | `SMALLINT` | NOT NULL | — | — |
| `nombre` | `VARCHAR(60)` | NOT NULL | — | — |
| `tipo` | `VARCHAR(15)` | NOT NULL | — | — |
| `hora_inicio` | `TIME` | NOT NULL | — | — |
| `hora_fin` | `TIME` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_bloques_horarios_tenant` (tenant_id) · `idx_bloques_horarios_tenant` (tenant_id)

### `calificaciones`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` · **RLS:** Activo (p_calificaciones_privacidad_select, p_calificaciones_privacidad_insert, p_calificaciones_privacidad_update, p_calificaciones_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `publicada` | `BOOLEAN` | NULL | — | — |
| `publicada_en` | `TIMESTAMP` | NULL | — | — |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `evaluacion_id` | `UUID` | NOT NULL | `evaluaciones.id` | — |
| `matricula_id` | `UUID` | NOT NULL | `matriculas.id` | — |
| `nota_vigesimal` | `NUMERIC(4,2)` | NULL | — | — |
| `nota_literal` | `nivel_logro_cneb_enum` | NOT NULL | — | — |
| `version_lock` | `INT` | NOT NULL | — | — |
| `registrado_por` | `UUID` | NULL | `usuarios.id` | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_calificaciones_matricula_tenant` | NULL | `matriculas.tenant_id, id` | — |

**Índices:** `idx_calificaciones_evaluacion` (evaluacion_id) · `idx_calificaciones_matricula_eval_pub` (matricula_id) · `idx_calificaciones_tenant` (tenant_id) · `idx_calificaciones_tenant_evaluacion` (tenant_id) · `idx_calificaciones_evaluacion` (evaluacion_id) · `idx_calificaciones_evaluacion` (evaluacion_id) · `idx_calificaciones_tenant_evaluacion` (tenant_id) · `idx_calificaciones_matricula_eval_pub` (matricula_id)

### `carga_lectiva`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_carga_lectiva_privacidad_select, p_carga_lectiva_privacidad_insert, p_carga_lectiva_privacidad_update, p_carga_lectiva_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `seccion_id` | `UUID` | NOT NULL | — | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | — | — |
| `horas_semanales` | `SMALLINT` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_asignaciones_docente_seccion` (tenant_id) · `idx_carga_docente` (tenant_id) · `idx_carga_lectiva_tenant` (tenant_id) · `uq_carga_vigente` (seccion_id, UNIQUE) · `uq_carga_vigente` (seccion_id, UNIQUE) · `idx_carga_docente` (tenant_id) · `idx_carga_lectiva_tenant` (tenant_id) · `idx_asignaciones_docente_seccion` (tenant_id)

### `carnes_escolares`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** Activo (p_carnes_escolares_privacidad_select, p_carnes_escolares_privacidad_insert, p_carnes_escolares_privacidad_update, p_carnes_escolares_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `codigo_qr_token` | `VARCHAR(64)` | UNIQUE, NOT NULL | — | — |
| `fecha_emision` | `DATE` | NULL | — | — |
| `activo` | `BOOLEAN` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `codigo_verificacion` | `CHAR(48)` | NULL | — | — |
| `revocada_en` | `TEXT` | NULL | — | — |
| `CONSTRAINT` | `fk_carnes_escolares_estudiante_tenant` | NULL | `personas.tenant_id, id` | — |

**Índices:** `idx_carnes_token` (codigo_qr_token) · `idx_carnes_escolares_tenant` (tenant_id) · `idx_carnes_token` (codigo_qr_token) · `idx_carnes_token` (codigo_qr_token) · `idx_carnes_token` (codigo_qr_token) · `idx_carnes_token` (codigo_qr_token)

### `citas_apoderados`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `franja_id` | `UUID` | NOT NULL | `franjas_atencion.id` | — |
| `apoderado_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `motivo` | `TEXT` | NOT NULL | — | — |
| `convocada_por_docente` | `BOOLEAN` | NULL | — | — |
| `estado` | `VARCHAR(20)` | NULL | — | — |
| `acuerdos` | `TEXT` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `CONSTRAINT` | `fk_citas_estudiante` | NULL | `personas.id` | — |

**Índices:** `uq_cita_por_franja` (franja_id, UNIQUE) · `uq_cita_por_franja` (franja_id, UNIQUE) · `uq_cita_por_franja` (franja_id, UNIQUE) · `uq_cita_por_franja` (franja_id, UNIQUE) · `uq_cita_por_franja` (franja_id, UNIQUE)

### `competencias`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `nombre` | `VARCHAR(200)` | NOT NULL | — | — |
| `orden` | `SMALLINT` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_competencias_tenant` (tenant_id) · `idx_competencias_tenant` (tenant_id)

### `comunicados_cartelera`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `titulo` | `VARCHAR(200)` | NOT NULL | — | — |
| `cuerpo` | `TEXT` | NOT NULL | — | — |
| `categoria` | `VARCHAR(50)` | NULL | — | — |
| `publicado_por` | `UUID` | NULL | `usuarios.id` | — |
| `publicado` | `BOOLEAN` | NULL | — | — |
| `fecha_publicacion` | `DATE` | NULL | — | — |
| `archivo_adjunto_url` | `TEXT` | NULL | — | — |

### `conclusiones_descriptivas`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_conclusiones_privacidad_select, p_conclusiones_privacidad_insert, p_conclusiones_privacidad_update, p_conclusiones_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `matricula_id` | `UUID` | NOT NULL | `matriculas.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `conclusion_texto` | `TEXT` | NOT NULL | — | — |
| `es_banco` | `BOOLEAN` | NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_conclusiones_descriptivas_matricula_tenant` | NULL | `matriculas.tenant_id, id` | — |

**Índices:** `idx_conclusiones_descriptivas_tenant` (tenant_id) · `idx_conclusiones_matricula_curso_periodo` (tenant_id) · `idx_conclusiones_matricula_curso_periodo` (tenant_id)

### `configuracion_institucional`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `UUID` | PK, NOT NULL | `instituciones.id` | — |
| `zona_horaria` | `VARCHAR(40)` | NOT NULL | — | — |
| `escudo_url` | `TEXT` | NULL | — | — |
| `membrete_texto` | `TEXT` | NULL | — | — |
| `tolerancia_tardanza_min` | `SMALLINT` | NOT NULL | — | — |
| `umbral_ausentismo_pct` | `NUMERIC(5,2)` | NOT NULL | — | — |
| `minutos_inactividad_sesion` | `SMALLINT` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

### `consentimientos_datos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `version_texto` | `VARCHAR(20)` | NOT NULL | — | — |
| `aceptado_en` | `TIMESTAMP` | NOT NULL | — | — |
| `ip_origen` | `VARCHAR(45)` | NOT NULL | — | — |
| `revocado_en` | `TIMESTAMP` | NULL | — | — |
| `persona_id` | `TEXT` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_consentimientos_usuario` (usuario_id) · `idx_consentimientos_persona` (persona_id) · `idx_consentimientos_tenant` (tenant_id) · `idx_consentimientos_usuario` (usuario_id) · `idx_consentimientos_usuario` (usuario_id) · `idx_consentimientos_tenant` (tenant_id) · `idx_consentimientos_usuario` (usuario_id)

### `credenciales_institucionales`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_credenciales_institucionales_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `persona_id` | `UUID` | NOT NULL | — | — |
| `estamento` | `CHAR(3)` | NOT NULL | — | — |
| `cargo` | `VARCHAR(60)` | NULL | — | — |
| `codigo_qr_token` | `CHAR(64)` | NOT NULL | — | — |
| `codigo_verificacion` | `CHAR(48)` | NOT NULL | — | — |
| `fecha_emision` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `vigencia_hasta` | `DATE` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `revocada_en` | `TIMESTAMPTZ` | NULL | — | — |
| `motivo_revocacion` | `VARCHAR(200)` | NULL | — | — |
| `emitida_por` | `UUID` | NOT NULL | — | — |

**Índices:** `idx_credenciales_tenant` (tenant_id) · `uq_credenciales_activa` (tenant_id, UNIQUE) · `uq_credenciales_activa` (tenant_id, UNIQUE) · `idx_credenciales_tenant` (tenant_id)

### `cuadros_merito`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `matricula_id` | `UUID` | NOT NULL | `matriculas.id` | — |
| `puesto` | `INT` | NOT NULL | — | — |
| `promedio_ponderado` | `NUMERIC(4,2)` | NOT NULL | — | — |

### `cursos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `nivel` | `VARCHAR(10)` | NOT NULL | — | — |
| `nombre` | `VARCHAR(100)` | NOT NULL | — | — |
| `codigo_cneb` | `VARCHAR(20)` | NULL | — | — |
| `es_taller` | `BOOLEAN` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |
| `grado` | `SMALLINT` | NOT NULL | — | — |
| `horas_semanales` | `INTEGER` | NOT NULL | — | — |
| `orden` | `INTEGER` | NOT NULL | — | — |

**Índices:** `idx_cursos_tenant` (tenant_id) · `idx_cursos_tenant` (tenant_id)

### `dias_no_lectivos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `fecha` | `DATE` | NOT NULL | — | — |
| `tipo` | `VARCHAR(13)` | NOT NULL | — | — |
| `motivo` | `VARCHAR(150)` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_dias_no_lectivos_tenant` (tenant_id) · `idx_dias_no_lectivos_tenant` (tenant_id)

### `documentos_emitidos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** Activo (p_documentos_emitidos_privacidad_select, p_documentos_emitidos_privacidad_insert, p_documentos_emitidos_privacidad_update, p_documentos_emitidos_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `tipo` | `tipo_documento_escolar_enum` | NOT NULL | — | — |
| `estudiante_id` | `UUID` | NULL | `usuarios.id` | — |
| `token_verificacion` | `VARCHAR(64)` | UNIQUE, NOT NULL | — | — |
| `hash_sha256` | `VARCHAR(64)` | NOT NULL | — | — |
| `metadata_snapshot_json` | `JSONB` | NOT NULL | — | — |
| `emitido_por` | `UUID` | NULL | `usuarios.id` | — |
| `fecha_emision` | `TIMESTAMP` | NULL | — | — |
| `activo` | `BOOLEAN` | NULL | — | — |
| `CONSTRAINT` | `fk_documentos_estudiante` | NULL | `personas.id` | — |

**Índices:** `idx_documentos_token` (token_verificacion) · `idx_documentos_tenant_estudiante_fecha` (tenant_id) · `idx_documentos_token` (token_verificacion) · `idx_documentos_token` (token_verificacion) · `idx_documentos_token` (token_verificacion) · `idx_documentos_tenant_estudiante_fecha` (tenant_id) · `idx_documentos_token` (token_verificacion)

### `enlaces_acceso`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NOT NULL | — | — |
| `proposito` | `VARCHAR(16)` | NOT NULL | — | — |
| `token_hash` | `CHAR(64)` | UNIQUE, NOT NULL | — | — |
| `expira_en` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `usado_en` | `TIMESTAMPTZ` | NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_enlaces_usuario_vigentes` (tenant_id) · `idx_enlaces_usuario_vigentes` (tenant_id, usuario_id, proposito, expira_en)

### `envios_correo`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `notificacion_id` | `UUID` | NOT NULL | `notificaciones.id` | — |
| `estado` | `VARCHAR(10)` | NULL | — | — |
| `intentos` | `INT` | NULL | — | — |
| `ultimo_error` | `TEXT` | NULL | — | — |
| `enviado_en` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `proximo_intento_en` | `timestamptz` | NOT NULL | — | — |

**Índices:** `idx_envios_pendientes` (estado) · `idx_envios_pendientes` (estado) · `idx_envios_reintento` (proximo_intento_en) · `idx_envios_tenant` (tenant_id) · `idx_envios_pendientes` (estado) · `idx_envios_pendientes` (estado) · `idx_envios_tenant` (tenant_id) · `idx_envios_reintento` (proximo_intento_en) · `idx_envios_pendientes` (estado)

### `escalas_calificacion`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `nivel` | `VARCHAR(10)` | NOT NULL | — | — |
| `modalidad` | `VARCHAR(16)` | NOT NULL | — | — |
| `estado` | `VARCHAR(11)` | NOT NULL | — | — |
| `aprobada_por` | `UUID` | NULL | — | — |
| `aprobada_en` | `TIMESTAMPTZ` | NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_escalas_calificacion_tenant` (tenant_id) · `uq_escalas_vigente` (tenant_id, UNIQUE) · `uq_escalas_vigente` (tenant_id, UNIQUE) · `idx_escalas_calificacion_tenant` (tenant_id)

### `evaluaciones`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_evaluaciones_privacidad_select, p_evaluaciones_privacidad_insert, p_evaluaciones_privacidad_update, p_evaluaciones_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `nombre` | `VARCHAR(100)` | NOT NULL | — | — |
| `peso` | `NUMERIC(3,2)` | NULL | — | — |
| `cerrada` | `BOOLEAN` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_evaluaciones_seccion_tenant` | NULL | `grados_secciones.tenant_id, id` | — |

**Índices:** `idx_evaluaciones_seccion_curso_periodo` (tenant_id) · `idx_evaluaciones_tenant` (tenant_id) · `idx_evaluaciones_seccion_curso_periodo` (tenant_id)

### `expedientes_adjuntos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `expediente_id` | `UUID` | NOT NULL | `expedientes_mesa_partes.id` | — |
| `archivo_url` | `TEXT` | NOT NULL | — | — |
| `nombre_original` | `VARCHAR(200)` | NOT NULL | — | — |
| `mime_type` | `VARCHAR(50)` | NOT NULL | — | — |
| `tamano_bytes` | `INT` | NOT NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |

**Índices:** `idx_exp_adjuntos_tenant` (tenant_id) · `idx_exp_adjuntos_tenant` (tenant_id)

### `expedientes_correlativos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `UUID` | PK, NOT NULL | `instituciones.id` | — |
| `anio` | `INT` | PK, NOT NULL | — | — |
| `ultimo` | `INT` | NOT NULL | — | — |

### `expedientes_mesa_partes`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `numero` | `VARCHAR(20)` | NOT NULL | — | — |
| `tipo` | `VARCHAR(12)` | NOT NULL | — | — |
| `asunto` | `VARCHAR(200)` | NOT NULL | — | — |
| `descripcion` | `TEXT` | NOT NULL | — | — |
| `solicitante_nombre` | `VARCHAR(150)` | NOT NULL | — | — |
| `solicitante_dni` | `CHAR(8)` | NOT NULL | — | — |
| `solicitante_email` | `VARCHAR(100)` | NOT NULL | — | — |
| `solicitante_telefono` | `VARCHAR(20)` | NULL | — | — |
| `usuario_id` | `UUID` | NULL | `usuarios.id` | — |
| `codigo_seguimiento_hash` | `CHAR(64)` | UNIQUE, NOT NULL | — | — |
| `area_asignada` | `VARCHAR(60)` | NULL | — | — |
| `estado` | `VARCHAR(12)` | NULL | — | — |
| `plazo_vence` | `DATE` | NULL | — | — |
| `respuesta` | `TEXT` | NULL | — | — |
| `respondido_en` | `TIMESTAMP` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |

**Índices:** `idx_expedientes_bandeja` (tenant_id) · `idx_expedientes_bandeja` (tenant_id) · `idx_expedientes_bandeja` (tenant_id) · `idx_expedientes_bandeja` (tenant_id) · `idx_expedientes_bandeja` (tenant_id)

### `expedientes_movimientos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `BIGSERIAL` | PK, NOT NULL | — | — |
| `expediente_id` | `UUID` | NOT NULL | `expedientes_mesa_partes.id` | — |
| `accion` | `VARCHAR(30)` | NOT NULL | — | — |
| `de_area` | `VARCHAR(60)` | NULL | — | — |
| `a_area` | `VARCHAR(60)` | NULL | — | — |
| `comentario` | `TEXT` | NULL | — | — |
| `usuario_id` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |

**Índices:** `idx_exp_movimientos_tenant` (tenant_id) · `idx_exp_movimientos_tenant` (tenant_id)

### `exportaciones_siagie`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `tipo` | `VARCHAR(12)` | NOT NULL | — | — |
| `archivo_hash` | `CHAR(64)` | NOT NULL | — | — |
| `generado_por` | `UUID` | NOT NULL | `usuarios.id` | — |
| `generado_en` | `TIMESTAMP` | NULL | — | — |
| `estado` | `VARCHAR(22)` | NULL | — | — |
| `cargada_por` | `UUID` | NULL | `usuarios.id` | — |
| `cargada_en` | `TIMESTAMP` | NULL | — | — |

**Índices:** `idx_siagie_avance` (tenant_id) · `idx_siagie_avance` (tenant_id) · `idx_siagie_avance` (tenant_id) · `idx_siagie_avance` (tenant_id) · `idx_siagie_avance` (tenant_id)

### `fichas_apoderados_verificados`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_fichas_apoderados_verificados_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `uuid` | PK, NOT NULL | — | — |
| `tenant_id` | `uuid` | NOT NULL | `instituciones.id` | — |
| `fuente_ficha_id` | `uuid` | NOT NULL | — | — |
| `estudiante_id` | `uuid` | NOT NULL | — | — |
| `apoderado_documento_hash` | `char(64)` | NOT NULL | — | — |
| `parentesco` | `varchar(20)` | NOT NULL | — | — |
| `verificado_en` | `timestamptz` | NOT NULL | — | — |
| `revocado_en` | `timestamptz` | NULL | — | — |
| `registrado_en` | `timestamptz` | NOT NULL | — | — |

**Índices:** `idx_ficha_apoderado_fuente` (tenant_id) · `uq_ficha_apoderado_activa` (tenant_id, UNIQUE) · `uq_ficha_apoderado_activa` (tenant_id, estudiante_id, apoderado_documento_hash, parentesco, UNIQUE) · `idx_ficha_apoderado_fuente` (tenant_id, fuente_ficha_id)

### `franjas_atencion`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `inicio` | `TIMESTAMP` | NOT NULL | — | — |
| `fin` | `TIMESTAMP` | NOT NULL | — | — |
| `modalidad` | `VARCHAR(12)` | NOT NULL | — | — |
| `lugar_o_enlace` | `TEXT` | NULL | — | — |

**Índices:** `idx_franjas_docente` (docente_id) · `idx_franjas_docente` (docente_id) · `idx_franjas_docente` (docente_id) · `idx_franjas_docente` (docente_id) · `idx_franjas_docente` (docente_id)

### `grade_audit_history`
- **Fuente:** `backend/squad_3_calificaciones/migrations/001_grades.sql` · **RLS:** Activo (grade_history_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `VARCHAR(50)` | NOT NULL | — | — |
| `book_id` | `UUID` | NOT NULL | — | — |
| `action` | `VARCHAR(40)` | NOT NULL | — | — |
| `before_state` | `JSONB` | NULL | — | — |
| `after_state` | `JSONB` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | — | — |

**Índices:** `idx_grade_audit_history_tenant` (tenant_id) · `idx_grade_audit_history_book` (tenant_id) · `idx_grade_audit_history_tenant` (tenant_id) · `idx_grade_audit_history_book` (tenant_id)

### `gradebooks`
- **Fuente:** `backend/squad_3_calificaciones/migrations/001_grades.sql` · **RLS:** Activo (gradebooks_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `VARCHAR(50)` | NOT NULL | — | — |
| `revision` | `INTEGER` | NOT NULL | — | — |
| `state` | `JSONB` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | — | — |

**Índices:** `idx_gradebooks_tenant` (tenant_id) · `uq_gradebooks_scope` (tenant_id, UNIQUE) · `idx_gradebooks_tenant` (tenant_id) · `uq_gradebooks_scope` (tenant_id, UNIQUE)

### `grados_secciones`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** Activo (p_grados_secciones_privacidad_select, p_grados_secciones_privacidad_insert, p_grados_secciones_privacidad_update, p_grados_secciones_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `nivel` | `VARCHAR(50)` | NOT NULL | — | — |
| `grado` | `INT` | NOT NULL | — | — |
| `seccion` | `CHAR(1)` | NOT NULL | — | — |
| `aforo_maximo` | `INT` | NULL | — | — |
| `tutor_id` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `sede_id` | `TEXT` | NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_grados_secciones_tenant` (tenant_id) · `idx_grados_secciones_tenant` (tenant_id)

### `horarios_clase`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_horarios_clase_tenant, p_horarios_clase_privacidad_select, p_horarios_clase_privacidad_insert, p_horarios_clase_privacidad_update, p_horarios_clase_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `seccion_id` | `UUID` | NOT NULL | — | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `docente_id` | `UUID` | NOT NULL | — | — |
| `dia_semana` | `SMALLINT` | NOT NULL | — | — |
| `bloque_id` | `UUID` | NOT NULL | — | — |
| `aula_fisica` | `VARCHAR(60)` | NULL | — | — |
| `publicado` | `BOOLEAN` | NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_horarios_clase_docente` (tenant_id) · `idx_horarios_clase_tenant` (tenant_id) · `uq_horarios_docente_slot` (tenant_id, UNIQUE) · `uq_horarios_seccion_slot` (tenant_id, UNIQUE) · `uq_horarios_seccion_slot` (tenant_id, UNIQUE) · `uq_horarios_docente_slot` (tenant_id, UNIQUE) · `idx_horarios_clase_tenant` (tenant_id) · `idx_horarios_clase_docente` (tenant_id)

### `importaciones_nomina`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | `anios_lectivos.id` | — |
| `archivo_nombre` | `VARCHAR(200)` | NOT NULL | — | — |
| `archivo_hash` | `CHAR(64)` | NOT NULL | — | — |
| `total_filas` | `INT` | NOT NULL | — | — |
| `creados` | `INT` | NULL | — | — |
| `actualizados` | `INT` | NULL | — | — |
| `rechazados` | `INT` | NULL | — | — |
| `detalle_rechazos` | `JSONB` | NULL | — | — |
| `importado_por` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |

### `importaciones_notas`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `docente_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `firma_plantilla` | `CHAR(64)` | NOT NULL | — | — |
| `archivo_hash` | `CHAR(64)` | NOT NULL | — | — |
| `nuevas` | `INT` | NULL | — | — |
| `modificadas` | `INT` | NULL | — | — |
| `rechazadas` | `INT` | NULL | — | — |
| `detalle_rechazos` | `JSONB` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |

### `instituciones`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** Activo (p_instituciones_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `codigo_modular` | `VARCHAR(10)` | UNIQUE, NOT NULL | — | — |
| `nombre` | `VARCHAR(150)` | NOT NULL | — | — |
| `nivel_educativo` | `VARCHAR(50)` | NOT NULL | — | — |
| `direccion` | `TEXT` | NULL | — | — |
| `telefono` | `VARCHAR(20)` | NULL | — | — |
| `activo` | `BOOLEAN` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |
| `escudo_url` | `TEXT` | NULL | — | — |
| `membrete_texto` | `TEXT` | NULL | — | — |
| `created_by` | `UUID` | NULL | — | — |
| `estado_tenant` | `varchar(20)` | NULL | — | — |
| `CONSTRAINT` | `ck_instituciones_estado_activo` | NULL | — | — |

**Índices:** `idx_instituciones_estado_tenant` (estado_tenant) · `idx_instituciones_estado_tenant` (estado_tenant)

### `integraciones_redes`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `proveedor` | `VARCHAR(20)` | NOT NULL | — | — |
| `pagina_id` | `VARCHAR(50)` | NOT NULL | — | — |
| `pagina_nombre` | `VARCHAR(150)` | NULL | — | — |
| `token_cifrado` | `BYTEA` | NOT NULL | — | — |
| `token_expira_en` | `TIMESTAMP` | NULL | — | — |
| `estado` | `VARCHAR(16)` | NULL | — | — |
| `conectada_por` | `UUID` | NULL | `usuarios.id` | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |

### `invitaciones_apoderado`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `apoderado_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `token_hash` | `CHAR(64)` | UNIQUE, NOT NULL | — | — |
| `expira_en` | `TIMESTAMP` | NOT NULL | — | — |
| `usada_en` | `TIMESTAMP` | NULL | — | — |
| `creada_por` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `CONSTRAINT` | `fk_invitaciones_estudiante` | NULL | `personas.id` | — |

### `logs_auditoria`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `BIGSERIAL` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NULL | `usuarios.id` | — |
| `modulo` | `VARCHAR(50)` | NOT NULL | — | — |
| `accion` | `VARCHAR(50)` | NOT NULL | — | — |
| `tabla_afectada` | `VARCHAR(50)` | NULL | — | — |
| `registro_id` | `VARCHAR(50)` | NULL | — | — |
| `ip_origen` | `VARCHAR(45)` | NOT NULL | — | — |
| `user_agent` | `TEXT` | NULL | — | — |
| `payload_anterior` | `JSONB` | NULL | — | — |
| `payload_nuevo` | `JSONB` | NULL | — | — |
| `timestamp_utc` | `TIMESTAMP` | NOT NULL | — | — |
| `request_id` | `UUID` | NULL | — | — |
| `hash_previo` | `CHAR(64)` | NULL | — | — |
| `hash_registro` | `CHAR(64)` | NOT NULL | — | — |

**Índices:** `idx_audit_tenant_timestamp` (tenant_id) · `idx_audit_usuario` (usuario_id) · `idx_audit_modulo` (modulo) · `idx_logs_auditoria_modulo` (tenant_id) · `idx_logs_auditoria_tenant_fecha` (tenant_id) · `idx_logs_auditoria_tenant_id` (tenant_id) · `idx_logs_auditoria_usuario` (usuario_id) · `idx_logs_auditoria_modulo` (tenant_id) · `idx_logs_auditoria_tenant_fecha` (tenant_id) · `idx_logs_auditoria_tenant_id` (tenant_id) · `idx_logs_auditoria_usuario` (usuario_id) · `ux_logs_auditoria_sucesor` (tenant_id, UNIQUE) · `idx_audit_tenant_timestamp` (tenant_id) · `idx_audit_usuario` (usuario_id) · `idx_audit_modulo` (modulo) · `idx_audit_tenant_timestamp` (tenant_id) · `idx_audit_usuario` (usuario_id) · `idx_audit_modulo` (modulo) · `idx_logs_auditoria_tenant_id` (tenant_id) · `idx_logs_auditoria_tenant_fecha` (tenant_id) · `idx_logs_auditoria_usuario` (usuario_id) · `idx_logs_auditoria_modulo` (tenant_id) · `idx_logs_auditoria_tenant_fecha` (tenant_id) · `idx_audit_tenant_timestamp` (tenant_id) · `idx_audit_usuario` (usuario_id) · `idx_audit_modulo` (modulo)

### `logs_auditoria_v2`
- **Fuente:** `database/d1/migrations/audit/0003_logs_auditoria_autoincrement.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `INTEGER` | PK, NOT NULL | — | — |
| `tenant_id` | `TEXT` | NOT NULL | — | — |
| `usuario_id` | `TEXT` | NULL | — | — |
| `modulo` | `TEXT` | NOT NULL | — | — |
| `accion` | `TEXT` | NOT NULL | — | — |
| `tabla_afectada` | `TEXT` | NULL | — | — |
| `registro_id` | `TEXT` | NULL | — | — |
| `ip_origen` | `TEXT` | NOT NULL | — | — |
| `user_agent` | `TEXT` | NULL | — | — |
| `request_id` | `TEXT` | NULL | — | — |
| `payload_anterior` | `TEXT` | NULL | — | — |
| `payload_nuevo` | `TEXT` | NULL | — | — |
| `hash_previo` | `TEXT` | NULL | — | — |
| `hash_registro` | `TEXT` | NOT NULL | — | — |
| `timestamp_utc` | `TEXT` | NOT NULL | — | — |

### `matriculas`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 2 - Matricula y Asistencia/esquema_datos.sql` · **RLS:** Activo (p_matriculas_privacidad_select, p_matriculas_privacidad_insert, p_matriculas_privacidad_update, p_matriculas_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | `anios_lectivos.id` | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `seccion_id` | `UUID` | NOT NULL | `grados_secciones.id` | — |
| `estado` | `estado_matricula_enum` | NULL | — | — |
| `fecha_matricula` | `DATE` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `fecha_retiro` | `DATE` | NOT NULL | — | — |
| `motivo_retiro` | `TEXT` | NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_matriculas_seccion` (seccion_id) · `idx_matriculas_seccion` (seccion_id) · `idx_matriculas_tenant` (tenant_id) · `idx_matriculas_tenant_seccion_estado` (tenant_id) · `idx_matriculas_seccion` (seccion_id) · `idx_matriculas_seccion` (seccion_id) · `idx_matriculas_tenant` (tenant_id) · `idx_matriculas_tenant_seccion_estado` (tenant_id) · `idx_matriculas_seccion` (seccion_id)

### `metricas_impacto_ssu`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `SERIAL` | PK, NOT NULL | — | — |
| `integrante_nombre` | `VARCHAR(100)` | NOT NULL | — | — |
| `horas_acumuladas` | `NUMERIC(5,2)` | NULL | — | — |
| `meta_horas` | `NUMERIC(5,2)` | NULL | — | — |
| `modulo_responsable` | `VARCHAR(100)` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |

### `noticias`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `titulo` | `VARCHAR(200)` | NOT NULL | — | — |
| `slug` | `VARCHAR(220)` | NOT NULL | — | — |
| `resumen` | `VARCHAR(300)` | NOT NULL | — | — |
| `cuerpo_html` | `TEXT` | NOT NULL | — | — |
| `portada_url` | `TEXT` | NULL | — | — |
| `portada_alt` | `VARCHAR(200)` | NULL | — | — |
| `categoria` | `VARCHAR(50)` | NULL | — | — |
| `etiquetas` | `TEXT[]` | NULL | — | — |
| `estado` | `VARCHAR(12)` | NULL | — | — |
| `publicar_en` | `TIMESTAMP` | NULL | — | — |
| `publicada_en` | `TIMESTAMP` | NULL | — | — |
| `autor_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `aprobada_por` | `UUID` | NULL | `usuarios.id` | — |
| `compartir_facebook` | `BOOLEAN` | NULL | — | — |
| `facebook_post_id` | `VARCHAR(100)` | NULL | — | — |
| `facebook_estado` | `VARCHAR(12)` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |
| `CONSTRAINT` | `uq_noticias_tenant_id` | UNIQUE, NULL | — | — |

**Índices:** `idx_noticias_publicadas` (tenant_id) · `idx_noticias_publicadas` (tenant_id) · `idx_noticias_publicadas` (tenant_id) · `idx_noticias_publicadas` (tenant_id) · `idx_noticias_publicadas` (tenant_id)

### `noticias_galeria`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `noticia_id` | `UUID` | NOT NULL | `noticias.id` | — |
| `imagen_url` | `TEXT` | NOT NULL | — | — |
| `miniatura_url` | `TEXT` | NOT NULL | — | — |
| `texto_alternativo` | `VARCHAR(200)` | NOT NULL | — | — |
| `orden` | `INT` | NULL | — | — |
| `tenant_id` | `UUID` | NULL | — | — |
| `CONSTRAINT` | `fk_noticias_galeria_noticia_tenant` | NULL | `noticias.tenant_id, id` | — |

**Índices:** `idx_noticias_galeria_tenant` (tenant_id)

### `notificaciones`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `categoria` | `VARCHAR(40)` | NOT NULL | — | — |
| `prioridad` | `VARCHAR(10)` | NULL | — | — |
| `titulo` | `VARCHAR(150)` | NOT NULL | — | — |
| `mensaje` | `TEXT` | NOT NULL | — | — |
| `enlace` | `TEXT` | NULL | — | — |
| `leida_en` | `TIMESTAMP` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `CONSTRAINT` | `fk_notificaciones_usuario` | NULL | `usuarios.tenant_id,id` | — |

**Índices:** `idx_notificaciones_no_leidas` (usuario_id) · `idx_notificaciones_no_leidas` (usuario_id) · `idx_notificaciones_retencion` (created_at) · `idx_notificaciones_no_leidas` (usuario_id) · `idx_notificaciones_no_leidas` (usuario_id) · `idx_notificaciones_retencion` (created_at, id) · `idx_notificaciones_no_leidas` (usuario_id)

### `operaciones_tenant`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_operaciones_tenant_bloqueada)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `uuid` | PK, NOT NULL | — | — |
| `solicitud_id` | `uuid` | UNIQUE, NULL | — | — |
| `tenant_id` | `uuid` | NOT NULL | `instituciones.id` | — |
| `codigo_modular` | `varchar(10)` | NOT NULL | — | — |
| `accion` | `varchar(32)` | NOT NULL | — | — |
| `actor_operador` | `varchar(120)` | NOT NULL | — | — |
| `motivo` | `text` | NOT NULL | — | — |
| `registrado_en` | `timestamptz` | NOT NULL | — | — |

**Índices:** `idx_operaciones_tenant_fecha` (tenant_id) · `idx_operaciones_tenant_fecha` (tenant_id, registrado_en)

### `perfiles_docentes`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_perfiles_docentes_tenant, p_perfiles_docentes_privacidad_select, p_perfiles_docentes_privacidad_insert, p_perfiles_docentes_privacidad_update, p_perfiles_docentes_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NOT NULL | — | — |
| `especialidad` | `VARCHAR(120)` | NULL | — | — |
| `grado_academico` | `VARCHAR(120)` | NULL | — | — |
| `biografia_corta` | `VARCHAR(600)` | NULL | — | — |
| `foto_url` | `TEXT` | NULL | — | — |
| `visible_en_portal` | `BOOLEAN` | NOT NULL | — | — |
| `orden_portal` | `SMALLINT` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_perfiles_docentes_tenant` (tenant_id) · `idx_perfiles_docentes_tenant` (tenant_id)

### `periodos_academicos`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | `anios_lectivos.id` | — |
| `tipo` | `periodo_academico_tipo_enum` | NULL | — | — |
| `numero` | `INT` | NOT NULL | — | — |
| `fecha_inicio` | `DATE` | NOT NULL | — | — |
| `fecha_fin` | `DATE` | NOT NULL | — | — |
| `fecha_limite_notas` | `TIMESTAMP` | NOT NULL | — | — |
| `cerrado` | `BOOLEAN` | NULL | — | — |
| `cerrado_por` | `UUID` | NULL | `usuarios.id` | — |
| `fecha_cierre` | `TIMESTAMP` | NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_periodos_academicos_tenant` (tenant_id) · `idx_periodos_academicos_tenant` (tenant_id)

### `permisos_core`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `codigo` | `varchar(80)` | PK, NOT NULL | — | — |
| `descripcion` | `varchar(200)` | NOT NULL | — | — |

### `permisos_dinamicos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (sin política nombrada)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `codigo` | `VARCHAR(80)` | NOT NULL | — | — |
| `nombre` | `VARCHAR(120)` | NOT NULL | — | — |
| `modulo` | `VARCHAR(60)` | NOT NULL | — | — |
| `ambito_silencioso` | `VARCHAR(30)` | NOT NULL | — | — |
| `descripcion` | `TEXT` | NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NULL | — | — |

### `personas`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `tipo_documento` | `VARCHAR(13)` | NOT NULL | — | — |
| `documento_cifrado` | `BYTEA` | NULL | — | — |
| `documento_hash` | `CHAR(64)` | NULL | — | — |
| `documento_ultimos4` | `CHAR(4)` | NULL | — | — |
| `nombres` | `VARCHAR(100)` | NOT NULL | — | — |
| `apellido_paterno` | `VARCHAR(100)` | NOT NULL | — | — |
| `apellido_materno` | `VARCHAR(100)` | NULL | — | — |
| `fecha_nacimiento` | `DATE` | NULL | — | — |
| `sexo` | `CHAR(1)` | NULL | — | — |
| `email` | `VARCHAR(254)` | NULL | — | — |
| `telefono` | `VARCHAR(20)` | NULL | — | — |
| `foto_url` | `TEXT` | NULL | — | — |
| `codigo_siagie` | `VARCHAR(20)` | NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | — | — |
| `nombre_busqueda` | `TEXT` | NULL | — | — |
| `CONSTRAINT` | `fk_personas_created_by` | NULL | `usuarios.id` | — |

**Índices:** `idx_personas_tenant` (tenant_id) · `uq_personas_siagie` (tenant_id, UNIQUE) · `idx_personas_nombre_busqueda` (tenant_id) · `idx_personas_tenant` (tenant_id) · `uq_personas_siagie` (tenant_id, UNIQUE) · `idx_personas_nombre_trgm` ((nombres)

### `plan_estudios`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `anio_lectivo_id` | `UUID` | NOT NULL | — | — |
| `nivel` | `VARCHAR(10)` | NOT NULL | — | — |
| `grado` | `SMALLINT` | NOT NULL | — | — |
| `curso_id` | `UUID` | NOT NULL | — | — |
| `horas_semanales` | `SMALLINT` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_plan_estudios_tenant` (tenant_id) · `idx_plan_estudios_tenant` (tenant_id)

### `plazos_registro_notas`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 3 - Calificaciones y Modo Excel/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `periodo_id` | `UUID` | NOT NULL | `periodos_academicos.id` | — |
| `evaluacion_id` | `UUID` | NULL | `evaluaciones.id` | — |
| `fecha_limite` | `TIMESTAMP` | NOT NULL | — | — |
| `dias_recordatorio` | `INT` | NULL | — | — |
| `umbral_llamado_dias` | `INT` | NULL | — | — |
| `creado_por` | `UUID` | NULL | `usuarios.id` | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |

### `preferencias_notificacion`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `usuario_id` | `UUID` | PK, NOT NULL | `usuarios.id` | — |
| `categoria` | `VARCHAR(40)` | PK, NOT NULL | — | — |
| `por_correo` | `BOOLEAN` | NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `CONSTRAINT` | `ck_preferencia_seguridad_correo` | NULL | — | — |

**Índices:** `idx_preferencias_tenant` (tenant_id) · `idx_preferencias_tenant` (tenant_id)

### `preferencias_usuario` — Preferencias personales de interfaz de cada usuario (SDD-2026-032).
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_preferencias_usuario_propias)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `UUID` | PK, NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | PK, NOT NULL | — | — |
| `tema` | `tema_interfaz_enum` | NOT NULL | — | Tema de la intranet: CLARO, OSCURO o SISTEMA (sigue al sistema operativo). |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

### `rangos_escala`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `escala_id` | `UUID` | NOT NULL | — | — |
| `nivel_logro` | `nivel_logro_cneb_enum` | NOT NULL | — | — |
| `nota_minima` | `NUMERIC(4,2)` | NULL | — | — |
| `nota_maxima` | `NUMERIC(4,2)` | NULL | — | — |
| `descripcion` | `VARCHAR(150)` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_rangos_escala_tenant` (tenant_id) · `idx_rangos_escala_tenant` (tenant_id)

### `rol_dinamico_permisos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (sin política nombrada)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `UUID` | PK, NOT NULL | `instituciones.id` | — |
| `rol_dinamico_id` | `UUID` | PK, NOT NULL | `roles_dinamicos.id` | — |
| `permiso_codigo` | `VARCHAR(80)` | PK, NOT NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |

### `rol_permisos_core`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_rol_permisos_core_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `uuid` | PK, NOT NULL | `instituciones.id` | — |
| `rol_id` | `int` | PK, NOT NULL | `roles.id` | — |
| `permiso_codigo` | `varchar(80)` | PK, NOT NULL | `permisos_core.codigo` | — |
| `created_at` | `timestamptz` | NOT NULL | — | — |
| `created_by` | `uuid` | NULL | `usuarios.id` | — |

### `roles`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `SERIAL` | PK, NOT NULL | — | — |
| `codigo` | `rol_usuario_enum` | UNIQUE, NOT NULL | — | — |
| `nombre` | `VARCHAR(50)` | NOT NULL | — | — |
| `descripcion` | `TEXT` | NULL | — | — |
| `ambito_silencioso` | `VARCHAR(30)` | NULL | — | — |

### `roles_dinamicos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (sin política nombrada)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `codigo` | `VARCHAR(60)` | NOT NULL | — | — |
| `nombre` | `VARCHAR(100)` | NOT NULL | — | — |
| `ambito_silencioso` | `VARCHAR(30)` | NOT NULL | — | — |
| `prioridad_distincion` | `INT` | NOT NULL | — | — |
| `descripcion` | `TEXT` | NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NULL | — | — |

### `rs_asistencia_mensual`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `TEXT` | NULL | — | — |
| `anio_lectivo_id` | `TEXT` | NULL | — | — |
| `grado_seccion_id` | `TEXT` | NULL | — | — |
| `mes` | `TEXT` | NULL | — | — |
| `estudiantes` | `INTEGER` | NULL | — | — |
| `total_registros` | `INTEGER` | NULL | — | — |
| `presentes` | `INTEGER` | NULL | — | — |
| `tardanzas` | `INTEGER` | NULL | — | — |
| `faltas_justificadas` | `INTEGER` | NULL | — | — |
| `faltas_injustificadas` | `INTEGER` | NULL | — | — |
| `porcentaje_asistencia` | `REAL` | NULL | — | — |
| `refrescado_en` | `TEXT` | NOT NULL | — | — |

### `rs_rendimiento_seccion`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `TEXT` | NULL | — | — |
| `seccion_id` | `TEXT` | NULL | — | — |
| `nivel` | `TEXT` | NULL | — | — |
| `grado` | `INTEGER` | NULL | — | — |
| `seccion` | `TEXT` | NULL | — | — |
| `periodo_id` | `TEXT` | NULL | — | — |
| `promedio_seccion_vigesimal` | `REAL` | NULL | — | — |
| `total_desaprobados` | `INTEGER` | NULL | — | — |
| `total_destacados` | `INTEGER` | NULL | — | — |
| `refrescado_en` | `TEXT` | NOT NULL | — | — |

### `sedes`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `nombre` | `VARCHAR(120)` | NOT NULL | — | — |
| `direccion` | `TEXT` | NULL | — | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_sedes_tenant` (tenant_id) · `idx_sedes_tenant` (tenant_id)

### `sesiones_usuario`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | NOT NULL | — | — |
| `familia_id` | `UUID` | NOT NULL | — | — |
| `refresh_hash` | `CHAR(64)` | UNIQUE, NOT NULL | — | — |
| `access_jti` | `UUID` | NOT NULL | — | — |
| `version_auth` | `INTEGER` | NOT NULL | — | — |
| `expira_en` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `ultima_actividad_en` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `revocada_en` | `TIMESTAMPTZ` | NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `updated_at` | `TIMESTAMPTZ` | NOT NULL | — | — |
| `created_by` | `UUID` | NOT NULL | `usuarios.id` | — |

**Índices:** `idx_sesiones_familia` (tenant_id) · `idx_sesiones_usuario_activas` (tenant_id) · `idx_sesiones_usuario_activas` (tenant_id, usuario_id, expira_en) · `idx_sesiones_familia` (tenant_id, familia_id)

### `solicitudes_certificado`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 5 - Secretaria y Portal Web/esquema_datos.sql` · **RLS:** Activo (p_solicitudes_cert_privacidad_select, p_solicitudes_cert_privacidad_insert, p_solicitudes_cert_privacidad_update, p_solicitudes_cert_privacidad_delete)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `tipo` | `tipo_documento_escolar_enum` | NOT NULL | — | — |
| `estudiante_id` | `UUID` | NOT NULL | `usuarios.id` | — |
| `periodos` | `UUID[]` | NULL | — | — |
| `motivo` | `TEXT` | NULL | — | — |
| `solicitante_usuario_id` | `UUID` | NULL | `usuarios.id` | — |
| `solicitante_dni` | `CHAR(8)` | NOT NULL | — | — |
| `solicitante_email` | `VARCHAR(100)` | NOT NULL | — | — |
| `estado` | `VARCHAR(12)` | NULL | — | — |
| `observacion` | `TEXT` | NULL | — | — |
| `documento_id` | `UUID` | NULL | `documentos_emitidos.id` | — |
| `aprobado_por` | `UUID` | NULL | `usuarios.id` | — |
| `emitido_en` | `TIMESTAMP` | NULL | — | — |
| `descarga_expira_en` | `TIMESTAMP` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `CONSTRAINT` | `fk_solicitudes_estudiante` | NULL | `personas.id` | — |

**Índices:** `idx_certificados_bandeja` (tenant_id) · `idx_certificados_bandeja` (tenant_id) · `idx_certificados_bandeja` (tenant_id) · `idx_certificados_bandeja` (tenant_id) · `idx_certificados_bandeja` (tenant_id)

### `squad3_grade_audit_history`
- **Fuente:** `database/d1/migrations/audit/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `TEXT` | PK, NOT NULL | — | — |
| `tenant_id` | `TEXT` | NOT NULL | — | — |
| `book_id` | `TEXT` | NOT NULL | — | — |
| `action` | `TEXT` | NOT NULL | — | — |
| `before_state` | `TEXT` | NULL | — | — |
| `after_state` | `TEXT` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | — | — |

**Índices:** `idx_grade_audit_history_book` (tenant_id) · `idx_grade_audit_history_tenant` (tenant_id)

### `squad3_gradebooks`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `TEXT` | PK, NOT NULL | — | — |
| `tenant_id` | `TEXT` | NOT NULL | — | — |
| `revision` | `INTEGER` | NOT NULL | — | — |
| `state` | `TEXT` | NOT NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | — | — |

**Índices:** `idx_gradebooks_tenant` (tenant_id) · `uq_gradebooks_scope` (tenant_id, UNIQUE)

### `tenant_config_operativa`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (p_tenant_config_operativa_tenant)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `uuid` | PK, NOT NULL | `instituciones.id` | — |
| `origenes_permitidos` | `text[]` | NOT NULL | — | — |
| `correo_remitente` | `varchar(254)` | NULL | — | — |
| `limite_rpm` | `integer` | NOT NULL | — | — |
| `limite_jobs` | `integer` | NOT NULL | — | — |
| `created_at` | `timestamptz` | NOT NULL | — | — |
| `updated_at` | `timestamptz` | NOT NULL | — | — |
| `created_by` | `uuid` | NOT NULL | — | — |

### `usuario_roles`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `usuario_id` | `UUID` | PK, NOT NULL | `usuarios.id` | — |
| `rol_id` | `INT` | PK, NOT NULL | `roles.id` | — |
| `id` | `UUID` | NOT NULL | — | — |
| `tenant_id` | `TEXT` | NOT NULL | `instituciones.id` | — |
| `activo` | `INTEGER` | NOT NULL | — | — |
| `revocado_en` | `TEXT` | NULL | — | — |
| `created_at` | `TEXT` | NOT NULL | — | — |
| `updated_at` | `TEXT` | NOT NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `PRIMARY` | `KEY (id)` | NOT NULL | `instituciones.id` | — |

**Índices:** `idx_usuario_roles_tenant` (tenant_id) · `uq_usuario_roles_vigente` (usuario_id, UNIQUE) · `uq_usuario_roles_vigente` (usuario_id, UNIQUE) · `idx_usuario_roles_tenant` (tenant_id)

### `usuario_roles_dinamicos`
- **Fuente:** `database/d1/migrations/core/0001_esquema.sql` · **RLS:** Activo (sin política nombrada)

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `tenant_id` | `UUID` | PK, NOT NULL | `instituciones.id` | — |
| `usuario_id` | `UUID` | PK, NOT NULL | `usuarios.id` | — |
| `rol_dinamico_id` | `UUID` | PK, NOT NULL | `roles_dinamicos.id` | — |
| `activo` | `BOOLEAN` | NOT NULL | — | — |
| `created_at` | `TIMESTAMPTZ` | NOT NULL | — | — |

### `usuarios`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 1 - Core y Seguridad/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |
| `id` | `UUID` | PK, NOT NULL | — | — |
| `tenant_id` | `UUID` | NOT NULL | `instituciones.id` | — |
| `username` | `VARCHAR(50)` | NOT NULL | — | — |
| `dni` | `CHAR(8)` | NOT NULL | — | — |
| `email` | `VARCHAR(100)` | NOT NULL | — | — |
| `password_hash` | `VARCHAR(255)` | NOT NULL | — | — |
| `nombres` | `VARCHAR(100)` | NOT NULL | — | — |
| `apellidos` | `VARCHAR(100)` | NOT NULL | — | — |
| `telefono` | `VARCHAR(20)` | NULL | — | — |
| `estado` | `estado_usuario_enum` | NULL | — | — |
| `ultimo_login` | `TIMESTAMP` | NULL | — | — |
| `created_at` | `TIMESTAMP` | NULL | — | — |
| `updated_at` | `TIMESTAMP` | NULL | — | — |
| `fecha_baja` | `TIMESTAMP` | NULL | — | — |
| `motivo_baja` | `TEXT` | NULL | — | — |
| `baja_por` | `UUID` | NULL | `usuarios.id` | — |
| `codigo_siagie` | `VARCHAR(20)` | NULL | — | — |
| `persona_id` | `UUID` | NOT NULL | — | — |
| `intentos_fallidos` | `INTEGER` | NOT NULL | — | — |
| `bloqueado_hasta` | `TEXT` | NULL | — | — |
| `created_by` | `TEXT` | NOT NULL | `usuarios.id` | — |
| `auth_version` | `INTEGER` | NOT NULL | — | — |
| `email_verificado_en` | `TEXT` | NULL | — | — |
| `ultimo_acceso_en` | `TEXT` | NULL | — | — |
| `ambito_silencioso` | `VARCHAR(30)` | NULL | — | — |
| `foto_url` | `TEXT` | NULL | — | — |
| `CONSTRAINT` | `fk_usuarios_baja_por` | NULL | `usuarios.tenant_id, id` | — |

**Índices:** `idx_usuarios_tenant` (tenant_id) · `idx_usuarios_dni` (dni) · `idx_usuarios_nombres_trgm` ((nombres) · `uq_usuarios_codigo_siagie` (tenant_id, UNIQUE) · `idx_usuarios_tenant` (tenant_id) · `idx_usuarios_tenant` (tenant_id) · `idx_usuarios_dni` (dni) · `idx_usuarios_nombres_trgm` ((nombres) · `uq_usuarios_codigo_siagie` (tenant_id, UNIQUE) · `idx_usuarios_tenant` (tenant_id) · `idx_usuarios_dni` (dni) · `idx_usuarios_nombres_trgm` ((nombres) · `uq_usuarios_codigo_siagie` (tenant_id, UNIQUE) · `idx_usuarios_tenant` (tenant_id) · `idx_usuarios_dni` (dni) · `idx_usuarios_nombres_trgm` ((nombres) · `uq_usuarios_codigo_siagie` (tenant_id, UNIQUE)

### `vm_asistencia_mensual`
- **Fuente:** `database/migrations/20261122000100_s2_s5_cierre_brechas.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |

**Índices:** `uq_vm_asistencia_mensual` (tenant_id, UNIQUE) · `idx_vm_asistencia_mensual_mes` (tenant_id)

### `vm_rendimiento_seccion`
- **Fuente:** `D - Base 1 - 01092026/Fase 2/Arquitectura/Squad 4 - Analitica y Dashboards/esquema_datos.sql` · **RLS:** No configurado

| Columna | Tipo | Restricciones | Relación FK | Descripción |
| :--- | :--- | :--- | :--- | :--- |

**Índices:** `idx_vm_rendimiento_uid` (seccion_id, UNIQUE) · `idx_vm_rendimiento_uid` (seccion_id, UNIQUE) · `idx_vm_rendimiento_uid` (seccion_id, UNIQUE) · `idx_vm_rendimiento_uid` (seccion_id, UNIQUE)

---

## 5. Enums del Esquema

- **`rol_usuario_enum`**: `SUPERADMIN`, `DIRECTIVO`, `DOCENTE`, `ESTUDIANTE`, `PORTERIA` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/esquema-datos.sql)*
- **`estado_usuario_enum`**: `ACTIVO`, `INACTIVO`, `BLOQUEADO`, `PENDIENTE_CAMBIO_CLAVE` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/esquema-datos.sql)*
- **`periodo_academico_tipo_enum`**: `BIMESTRE`, `TRIMESTRE` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/esquema-datos.sql)*
- **`estado_matricula_enum`**: `REGULAR`, `EXTEMPORANEA`, `RETIRADO`, `TRASLADADO` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql)*
- **`estado_asistencia_enum`**: `PRESENTE`, `TARDANZA_JUSTIFICADA`, `TARDANZA_INJUSTIFICADA`, `FALTA_JUSTIFICADA`, `FALTA_INJUSTIFICADA` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql)*
- **`origen_asistencia_enum`**: `KIOSCO_PORTERIA`, `AULA_DOCENTE`, `REGULARIZACION_MANUAL` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql)*
- **`tipo_documento_escolar_enum`**: `BOLETA_NOTAS`, `CERTIFICADO_ESTUDIOS`, `CONSTANCIA_MATRICULA`, `ACTA_OFICIAL` *(pagpa-docs-repo/03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/esquema-datos.sql)*
- **`nivel_logro_cneb_enum`**: `AD`, `A`, `B`, `C` *(database/migrations/20261022000000_baseline_consolidado.sql)*
- **`tema_interfaz_enum`**: `CLARO`, `OSCURO`, `SISTEMA` *(database/migrations/20261123000100_s1_preferencias_usuario.sql)*
