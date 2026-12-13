# Catálogo Maestro de Casos de Uso del Sistema (Fase 2)

### Planteles de Aplicación "Guamán Poma de Ayala" — UNSCH (SSU IS-480)

Este directorio documenta la especificación formal de los **89 Casos de Uso del Sistema** que implementan la totalidad de los Requisitos Funcionales (`RF-01` al `RF-89`), organizados modularmente en **5 Squads Técnicos Especializados**.

---

## 1. Organización y Distribución por Squads de Trabajo

| Squad | Responsable Técnico | Módulos a Cargo | Casos de Uso | Requisitos Trazables | Enfoque Principal |
|---|---|---|---|---|---|
| [**Squad 1: Core y Seguridad**](squad-1-core-y-seguridad/readme.md) | Brandon Fernando Montero Gutiérrez (`@brandonmontero27-g`) | M1, M2, M3, M12 | **22 CUs** (CU-SEG, CU-USR, CU-INS, CU-AUD) | `RF-01` al `RF-14`<br>`RF-65` al `RF-68`<br>`RF-72`, `RF-73`, `RF-75` y `RF-76` | Seguridad, JWT, RBAC, configuración escolar, multi-tenant y auditoría inmutable (Ley 29733). |
| [**Squad 2: Matrícula y Asistencia**](squad-2-matricula-y-asistencia/readme.md) | Eduardo Sebastian Paipay Vega (`@Eduardo-Sebastian-Paipay-Vega`) | M4, M5, M6, M7 | **24 CUs** (CU-ACD, CU-AST, CU-PRA, CU-DOC) | `RF-15` al `RF-35`<br>`RF-74`, `RF-77`, `RF-78` | Matrícula, Kiosco de portería Offline-First (IndexedDB), carnés QR, WebSockets y control de horas. |
| [**Squad 3: Calificaciones y Modo Excel**](squad-3-calificaciones-y-modo-excel/readme.md) | Steve Smith Ovalle Luyo (`@steveovalle27-lgtm`) | M8 | **15 CUs** (CU-NOT) | `RF-36` al `RF-46`, `RF-79` al `RF-82` | Planilla interactiva "Modo Excel", debounce 400ms, banco de conclusiones MINEDU y conversión dual. |
| [**Squad 4: Analítica y Dashboards**](squad-4-analitica-y-dashboards/readme.md) | Grissel Arascely Rodríguez Quispe (`@Arascely`) | M9, M10 | **14 CUs** (CU-MAP, CU-DSH) | `RF-47` al `RF-58`, `RF-83`, `RF-89` | Mapas de calor con navegación Drill-Down, alertas de deserción, Ficha 360° y tablero SSU IS-480. |
| [**Squad 5: Secretaría y Portal Web**](squad-5-secretaria-y-portal-web/readme.md) | Cesar Antonio Leon Reyna (`@cesarleon27-ai`) | M11, M13 | **14 CUs** (CU-REP, CU-PUB) | `RF-59` al `RF-64`, `RF-86` al `RF-88`<br>`RF-69` al `RF-71`, `RF-84`, `RF-85` | Libretas y actas en PDF, verificación criptográfica SHA-256 + QR público, cartelera y portal web. |

---

## 2. Matriz General de Actores del Sistema

| Actor | Responsabilidad Primaria | Squads con los que Interactúa |
|---|---|---|
| **Superadmin / Administrador** | Configuración general, gestión de usuarios, roles, sedes, periodos y auditoría. | Squad 1, Squad 2, Squad 4, Squad 5 |
| **Director / Subdirector** | Aprobación de actas, supervisión integral, mapas de calor, reportes y métricas SSU. | Squad 1, Squad 2, Squad 3, Squad 4, Squad 5 |
| **Docente (Nombrado/Contratado)** | Registro de notas (Modo Excel), conclusiones CNEB, asistencia en aula y reprogramación. | Squad 2, Squad 3, Squad 4 |
| **Practicante Preprofesional** | Marcación de jornada, registro asistido de notas y seguimiento de horas SSU IS-480. | Squad 2, Squad 3, Squad 4 |
| **Personal de Portería ('Wachiman')** | Operación del Kiosco Offline-First de asistencia y validación de carnés con código QR. | Squad 2 |
| **Estudiante** | Consulta de notas consolidadas, historial de asistencia y carné escolar digital. | Squad 2, Squad 3, Squad 4, Squad 5 |
| **Público General / Comunidad UNSCH** | Consulta del portal de difusión digital y verificación pública de documentos con QR. | Squad 5 |

---

## 3. Catálogo Completo de Casos de Uso por Squad

### [Squad 1: Core, Seguridad, Configuración y Auditoría](squad-1-core-y-seguridad/readme.md)

**Responsable:** Brandon Fernando Montero Gutiérrez (`@brandonmontero27-g`) | **Total:** 22 Casos de Uso

| ID | Requisito | Título del Caso de Uso | Frecuencia |
|---|---|---|---|
| [CU-SEG-01](squad-1-core-y-seguridad/cu-seg-01.md) | [RF-01](../requisitos-funcionales/squad-1-core-y-seguridad/rf-01.md) | Iniciar Sesión en la Plataforma | Muy Alta (Múltiples veces por día) |
| [CU-SEG-02](squad-1-core-y-seguridad/cu-seg-02.md) | [RF-02](../requisitos-funcionales/squad-1-core-y-seguridad/rf-02.md) | Cierre de Sesión Seguro y Terminación por Inactividad | Alta (Al finalizar la jornada o cambio de turno) |
| [CU-SEG-03](squad-1-core-y-seguridad/cu-seg-03.md) | [RF-03](../requisitos-funcionales/squad-1-core-y-seguridad/rf-03.md) | Restablecimiento Asistido de Contraseñas de Acceso | Media |
| [CU-SEG-04](squad-1-core-y-seguridad/cu-seg-04.md) | [RF-04](../requisitos-funcionales/squad-1-core-y-seguridad/rf-04.md) | Control de Privilegios y Acceso Basado en Roles (RBAC) | Baja (Configuración inicial o reasignaciones) |
| [CU-USR-01](squad-1-core-y-seguridad/cu-usr-01.md) | [RF-05](../requisitos-funcionales/squad-1-core-y-seguridad/rf-05.md) | Registro y Alta Formal de Personal Institucional | Media |
| [CU-USR-02](squad-1-core-y-seguridad/cu-usr-02.md) | [RF-06](../requisitos-funcionales/squad-1-core-y-seguridad/rf-06.md) | Importación Masiva de Usuarios desde Archivos Excel / CSV | Baja (Inicio de año o semestre) |
| [CU-USR-03](squad-1-core-y-seguridad/cu-usr-03.md) | [RF-07](../requisitos-funcionales/squad-1-core-y-seguridad/rf-07.md) | Gestión de Sedes y Planteles Escolares Multi-Tenant | Muy Baja (Configuración inicial) |
| [CU-USR-04](squad-1-core-y-seguridad/cu-usr-04.md) | [RF-08](../requisitos-funcionales/squad-1-core-y-seguridad/rf-08.md) | Directorio Escolar y Búsqueda Rápida de Personal | Alta |
| [CU-USR-05](squad-1-core-y-seguridad/cu-usr-05.md) | [RF-09](../requisitos-funcionales/squad-1-core-y-seguridad/rf-09.md) | Gestión de Perfil Personal y Cambio Autónomo de Credenciales | Baja |
| [CU-USR-06](squad-1-core-y-seguridad/cu-usr-06.md) | [RF-72](../requisitos-funcionales/squad-1-core-y-seguridad/rf-72.md) | Modificación de Datos y Baja Lógica de Usuarios del Plantel | Media |
| [CU-USR-07](squad-1-core-y-seguridad/cu-usr-07.md) | [RF-73](../requisitos-funcionales/squad-1-core-y-seguridad/rf-73.md) | Reasignación Dinámica de Roles y Jerarquías del Personal | Baja (Inicio de año o cambios de cargo) |
| [CU-INS-01](squad-1-core-y-seguridad/cu-ins-01.md) | [RF-10](../requisitos-funcionales/squad-1-core-y-seguridad/rf-10.md) | Parametrización del Año Lectivo y Calendario Escolar | Baja (Anual) |
| [CU-INS-02](squad-1-core-y-seguridad/cu-ins-02.md) | [RF-11](../requisitos-funcionales/squad-1-core-y-seguridad/rf-11.md) | Apertura, Parametrización y Cierre de Periodos Académicos | Media (4 veces al año en régimen bimestral) |
| [CU-INS-03](squad-1-core-y-seguridad/cu-ins-03.md) | [RF-12](../requisitos-funcionales/squad-1-core-y-seguridad/rf-12.md) | Estructuración de Niveles Educativos, Grados y Secciones | Baja |
| [CU-INS-04](squad-1-core-y-seguridad/cu-ins-04.md) | [RF-13](../requisitos-funcionales/squad-1-core-y-seguridad/rf-13.md) | Definición de Escalas de Calificación Institucionales (Dual CNEB) | Muy Baja |
| [CU-INS-05](squad-1-core-y-seguridad/cu-ins-05.md) | [RF-14](../requisitos-funcionales/squad-1-core-y-seguridad/rf-14.md) | Parámetros Globales del Sistema y Membretes Institucionales | Baja |
| [CU-AUD-01](squad-1-core-y-seguridad/cu-aud-01.md) | [RF-65](../requisitos-funcionales/squad-1-core-y-seguridad/rf-65.md) | Registro Inmutable de Auditoría de Eventos y Seguridad | Constante (En cada petición sensible) |
| [CU-AUD-02](squad-1-core-y-seguridad/cu-aud-02.md) | [RF-66](../requisitos-funcionales/squad-1-core-y-seguridad/rf-66.md) | Trazabilidad Histórica de Modificaciones en Notas y Asistencias | Muy Alta (En cada guardado de notas o cambios de asistencia) |
| [CU-AUD-03](squad-1-core-y-seguridad/cu-aud-03.md) | [RF-67](../requisitos-funcionales/squad-1-core-y-seguridad/rf-67.md) | Módulo de Búsqueda y Monitoreo de Bitácoras de Auditoría | Media |
| [CU-AUD-04](squad-1-core-y-seguridad/cu-aud-04.md) | [RF-68](../requisitos-funcionales/squad-1-core-y-seguridad/rf-68.md) | Cumplimiento y Protección de Datos Personales (Ley N.° 29733) | Baja |
| [CU-USR-08](squad-1-core-y-seguridad/cu-usr-08.md) | [RF-75](../requisitos-funcionales/squad-1-core-y-seguridad/rf-75.md) | Cuenta del Apoderado con Vínculo Verificado y Consentimiento de Datos | Alta (Inicio del año escolar) |
| [CU-USR-09](squad-1-core-y-seguridad/cu-usr-09.md) | [RF-76](../requisitos-funcionales/squad-1-core-y-seguridad/rf-76.md) | Centro de Notificaciones Internas y por Correo Electrónico | Constante |

### [Squad 2: Gestión Académica, Matrícula y Asistencia Offline-First](squad-2-matricula-y-asistencia/readme.md)

**Responsable:** Eduardo Sebastian Paipay Vega (`@Eduardo-Sebastian-Paipay-Vega`) | **Total:** 24 Casos de Uso

| ID | Requisito | Título del Caso de Uso | Frecuencia |
|---|---|---|---|
| [CU-ACD-01](squad-2-matricula-y-asistencia/cu-acd-01.md) | [RF-15](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-15.md) | Registro, Filiación y Actualización de Ficha de Estudiante | Alta (En periodos de inscripción) |
| [CU-ACD-02](squad-2-matricula-y-asistencia/cu-acd-02.md) | [RF-16](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-16.md) | Matrícula Escolar y Asignación de Estudiantes a Secciones | Alta (Fase de matrícula) |
| [CU-ACD-03](squad-2-matricula-y-asistencia/cu-acd-03.md) | [RF-17](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-17.md) | Catálogo Curricular y Planes de Estudio oficiales según CNEB | Baja |
| [CU-ACD-04](squad-2-matricula-y-asistencia/cu-acd-04.md) | [RF-18](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-18.md) | Asignación y Distribución de Carga Lectiva Docente | Media |
| [CU-ACD-05](squad-2-matricula-y-asistencia/cu-acd-05.md) | [RF-19](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-19.md) | Consulta y Generación de Nóminas Oficiales de Aula | Alta |
| [CU-AST-01](squad-2-matricula-y-asistencia/cu-ast-01.md) | [RF-20](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-20.md) | Registro Ordinario de Asistencia Escolar en el Aula | Diaria (Al inicio de cada jornada) |
| [CU-AST-02](squad-2-matricula-y-asistencia/cu-ast-02.md) | [RF-21](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-21.md) | Registro de Ingreso Físico en Modo Kiosco de Portería ('Wachiman') | Muy Alta (Pico de 7:15 AM a 8:00 AM) |
| [CU-AST-03](squad-2-matricula-y-asistencia/cu-ast-03.md) | [RF-22](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-22.md) | Gestión y Justificación Formal de Inasistencias y Tardanzas | Media |
| [CU-AST-04](squad-2-matricula-y-asistencia/cu-ast-04.md) | [RF-23](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-23.md) | Consolidación y Consulta del Récord de Asistencia por Estudiante | Alta |
| [CU-AST-05](squad-2-matricula-y-asistencia/cu-ast-05.md) | [RF-24](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-24.md) | Detección y Generación de Alertas por Ausentismo Crónico | Diaria (Al finalizar la toma de asistencia) |
| [CU-AST-06](squad-2-matricula-y-asistencia/cu-ast-06.md) | [RF-25](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-25.md) | Operar Kiosco de Portería en Modo Offline-First y Sincronización Diferida | Alta (En contingencias de corte de internet en portería) |
| [CU-AST-07](squad-2-matricula-y-asistencia/cu-ast-07.md) | [RF-26](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-26.md) | Generación y Emisión Masiva de Carnés Escolares con Código QR Criptográfico | Baja (Inicio de año escolar) |
| [CU-AST-08](squad-2-matricula-y-asistencia/cu-ast-08.md) | [RF-27](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-27.md) | Toma Rápida en App Móvil y Difusión en Tiempo Real vía WebSockets | Diaria (Primera hora de clases) |
| [CU-PRA-01](squad-2-matricula-y-asistencia/cu-pra-01.md) | [RF-28](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-28.md) | Registro Diario de Jornada y Permanencia de Practicantes EPIS-UNSCH | Diaria (Entrada y Salida de turno) |
| [CU-PRA-02](squad-2-matricula-y-asistencia/cu-pra-02.md) | [RF-29](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-29.md) | Asignación de Docente Guía y Asesor Institucional | Baja (Inicio de ciclo universitario) |
| [CU-PRA-03](squad-2-matricula-y-asistencia/cu-pra-03.md) | [RF-30](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-30.md) | Cómputo Acumulado de Horas Efectivas de Prácticas Universitarias | Alta |
| [CU-PRA-04](squad-2-matricula-y-asistencia/cu-pra-04.md) | [RF-31](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-31.md) | Emisión de Fichas Oficiales de Prácticas para la UNSCH | Baja (Cierre de ciclo universitario) |
| [CU-PRA-05](squad-2-matricula-y-asistencia/cu-pra-05.md) | [RF-74](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-74.md) | Conformidad y Validación Periódica de Horas por el Docente Tutor | Semanal |
| [CU-DOC-01](squad-2-matricula-y-asistencia/cu-doc-01.md) | [RF-32](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-32.md) | Registro y Marcación de Horas Lectivas de Docentes Contratados | Diaria (Por cada bloque pedagógico) |
| [CU-DOC-02](squad-2-matricula-y-asistencia/cu-doc-02.md) | [RF-33](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-33.md) | Registro de Justificaciones y Reprogramación de Clases Docentes | Media |
| [CU-DOC-03](squad-2-matricula-y-asistencia/cu-doc-03.md) | [RF-34](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-34.md) | Consolidación Mensual de Cumplimiento de Horas Lectivas Dictadas | Mensual (Al cierre de cada mes) |
| [CU-DOC-04](squad-2-matricula-y-asistencia/cu-doc-04.md) | [RF-35](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-35.md) | Supervisión y Monitoreo de Cobertura y Puntualidad de Clases | Diaria / Continua |
| [CU-AST-09](squad-2-matricula-y-asistencia/cu-ast-09.md) | [RF-77](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-77.md) | Aviso Automático de Inasistencias y Tardanzas al Apoderado | Diaria (Al cierre de cada turno) |
| [CU-ACD-06](squad-2-matricula-y-asistencia/cu-acd-06.md) | [RF-78](../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-78.md) | Importación Masiva de Estudiantes y Matrícula desde Nóminas Excel (Formato SIAGIE) | Baja (Inicio del año escolar) |

### [Squad 3: Evaluación Pedagógica, Planilla Rápida y Motor CNEB](squad-3-calificaciones-y-modo-excel/readme.md)

**Responsable:** Steve Smith Ovalle Luyo (`@steveovalle27-lgtm`) | **Total:** 15 Casos de Uso

| ID | Requisito | Título del Caso de Uso | Frecuencia |
|---|---|---|---|
| [CU-NOT-01](squad-3-calificaciones-y-modo-excel/cu-not-01.md) | [RF-36](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-36.md) | Parametrización de Rúbricas y Evaluaciones por Asignatura | Media (Al inicio de cada periodo) |
| [CU-NOT-02](squad-3-calificaciones-y-modo-excel/cu-not-02.md) | [RF-37](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-37.md) | Ingreso, Edición y Publicación de Calificaciones en Tiempo Real | Muy Alta |
| [CU-NOT-03](squad-3-calificaciones-y-modo-excel/cu-not-03.md) | [RF-38](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-38.md) | Planilla Ágil de Notas en Modo Matriz Rápida ('Modo Excel / Teclado') | Muy Alta (Cierre de evaluaciones) |
| [CU-NOT-04](squad-3-calificaciones-y-modo-excel/cu-not-04.md) | [RF-39](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-39.md) | Asistente y Banco Estructurado de Conclusiones Descriptivas Sugeridas por Logro (MINEDU) | Alta (En cada cierre de bimestre) |
| [CU-NOT-05](squad-3-calificaciones-y-modo-excel/cu-not-05.md) | [RF-40](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-40.md) | Colaboración Supervisada de Practicantes en el Registro de Notas | Media |
| [CU-NOT-06](squad-3-calificaciones-y-modo-excel/cu-not-06.md) | [RF-41](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-41.md) | Cálculo Automatizado de Promedios Parciales, Bimestrales y Finales | Automática e Instantánea ante cualquier cambio |
| [CU-NOT-07](squad-3-calificaciones-y-modo-excel/cu-not-07.md) | [RF-42](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-42.md) | Cierre Oficial de Periodo Académico y Bloqueo de Modificación | Media (4 veces al año) |
| [CU-NOT-08](squad-3-calificaciones-y-modo-excel/cu-not-08.md) | [RF-43](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-43.md) | Flujo Extraordinario de Solicitud y Aprobación de Rectificación de Notas | Baja (Casos excepcionales) |
| [CU-NOT-09](squad-3-calificaciones-y-modo-excel/cu-not-09.md) | [RF-44](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-44.md) | Consulta Inmediata y Transparente de Calificaciones para Estudiantes | Alta |
| [CU-NOT-10](squad-3-calificaciones-y-modo-excel/cu-not-10.md) | [RF-45](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-45.md) | Llenado Asistido con Auto-Guardado en Segundo Plano (Debounce 400ms) | Constante durante la edición de notas |
| [CU-NOT-11](squad-3-calificaciones-y-modo-excel/cu-not-11.md) | [RF-46](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-46.md) | Motor de Conversión Escala Vigesimal (0-20) a Literal CNEB (AD, A, B, C) | Muy Alta |
| [CU-NOT-12](squad-3-calificaciones-y-modo-excel/cu-not-12.md) | [RF-79](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-79.md) | Programación de Tareas, Exámenes y Actividades Evaluativas con Calendario | Alta (Semanal) |
| [CU-NOT-13](squad-3-calificaciones-y-modo-excel/cu-not-13.md) | [RF-80](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-80.md) | Carga Masiva de Calificaciones desde Plantilla Excel Precargada | Alta (Cierre de evaluaciones) |
| [CU-NOT-14](squad-3-calificaciones-y-modo-excel/cu-not-14.md) | [RF-81](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-81.md) | Control de Plazos de Registro de Notas y Alertas Escalonadas a Docentes | Diaria (Proceso programado) |
| [CU-NOT-15](squad-3-calificaciones-y-modo-excel/cu-not-15.md) | [RF-82](../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-82.md) | Consulta de Notas, Tareas y Exámenes por el Apoderado | Alta |

### [Squad 4: Inteligencia de Datos, Mapas de Calor y Dashboards 360°](squad-4-analitica-y-dashboards/readme.md)

**Responsable:** Grissel Arascely Rodríguez Quispe (`@Arascely`) | **Total:** 14 Casos de Uso

| ID | Requisito | Título del Caso de Uso | Frecuencia |
|---|---|---|---|
| [CU-MAP-01](squad-4-analitica-y-dashboards/cu-map-01.md) | [RF-47](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-47.md) | Visualizar Mapa de Calor de Rendimiento Académico por Sección | Media (Cierre de bimestre y reuniones pedagógicas) |
| [CU-MAP-02](squad-4-analitica-y-dashboards/cu-map-02.md) | [RF-48](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-48.md) | Visualizar Mapa de Calor de Asistencia y Puntualidad | Semanal / Mensual |
| [CU-MAP-03](squad-4-analitica-y-dashboards/cu-map-03.md) | [RF-49](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-49.md) | Navegación Interactiva en Mapas de Calor con Zoom Jerárquico 'Drill-Down' | Alta durante análisis institucional |
| [CU-MAP-04](squad-4-analitica-y-dashboards/cu-map-04.md) | [RF-50](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-50.md) | Análisis Gráfico Comparativo de Rendimiento entre Secciones y Grados | Media |
| [CU-MAP-05](squad-4-analitica-y-dashboards/cu-map-05.md) | [RF-51](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-51.md) | Detección Visual de Asignaturas con Mayor Índice de Riesgo Académico | Media |
| [CU-DSH-01](squad-4-analitica-y-dashboards/cu-dsh-01.md) | [RF-52](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-52.md) | Tablero de Control Ejecutivo de Indicadores Clave para Dirección | Diaria |
| [CU-DSH-02](squad-4-analitica-y-dashboards/cu-dsh-02.md) | [RF-53](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-53.md) | Tablero de Control Curricular y Cumplimiento para Coordinación | Diaria / Semanal |
| [CU-DSH-03](squad-4-analitica-y-dashboards/cu-dsh-03.md) | [RF-54](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-54.md) | Tablero de Resumen Pedagógico y Clases Diarias para el Docente | Diaria (Al iniciar sesión) |
| [CU-DSH-04](squad-4-analitica-y-dashboards/cu-dsh-04.md) | [RF-55](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-55.md) | Generación Automatizada de Alertas de Deserción y Repitencia Escolar | Semanal / Al cierre de evaluaciones |
| [CU-DSH-05](squad-4-analitica-y-dashboards/cu-dsh-05.md) | [RF-56](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-56.md) | Ficha Integral y Radiografía Escolar 360° del Estudiante en 1 Clic | Alta durante atención a padres o consejos de grado |
| [CU-DSH-06](squad-4-analitica-y-dashboards/cu-dsh-06.md) | [RF-57](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-57.md) | Tablero de Seguimiento, Impacto y Acreditación del SSU (IS-480) | Semanal / Al cierre de ciclo |
| [CU-DSH-07](squad-4-analitica-y-dashboards/cu-dsh-07.md) | [RF-58](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-58.md) | Generador de Reportes de Diagnóstico Integral para Consejos Académicos | Bimestral |
| [CU-DSH-08](squad-4-analitica-y-dashboards/cu-dsh-08.md) | [RF-83](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-83.md) | Tablero de Cumplimiento y Puntualidad del Registro de Notas por Docente | Semanal / Al cierre de periodo |
| [CU-DSH-09](squad-4-analitica-y-dashboards/cu-dsh-09.md) | [RF-89](../requisitos-funcionales/squad-4-analitica-y-dashboards/rf-89.md) | Agenda de Citas entre Apoderados y Tutores o Docentes | Media |

### [Squad 5: Secretaría Digital, Criptografía Documental y Portal Web](squad-5-secretaria-y-portal-web/readme.md)

**Responsable:** Cesar Antonio Leon Reyna (`@cesarleon27-ai`) | **Total:** 14 Casos de Uso

| ID | Requisito | Título del Caso de Uso | Frecuencia |
|---|---|---|---|
| [CU-REP-01](squad-5-secretaria-y-portal-web/cu-rep-01.md) | [RF-59](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-59.md) | Emisión Oficial de Boletas de Información Escolar / Libretas en PDF | Bimestral / Anual |
| [CU-REP-02](squad-5-secretaria-y-portal-web/cu-rep-02.md) | [RF-60](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-60.md) | Verificación Pública Criptográfica de Documentos mediante Hash SHA-256 y Código QR | Alta |
| [CU-REP-03](squad-5-secretaria-y-portal-web/cu-rep-03.md) | [RF-61](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-61.md) | Generación del Cuadro de Mérito y Puestos de Honor Institucionales | Bimestral y Anual (Clausura escolar) |
| [CU-REP-04](squad-5-secretaria-y-portal-web/cu-rep-04.md) | [RF-62](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-62.md) | Emisión y Descarga del Registro Auxiliar Oficial y Actas Finales | Bimestral / Fin de Año |
| [CU-REP-05](squad-5-secretaria-y-portal-web/cu-rep-05.md) | [RF-63](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-63.md) | Reportes Consolidados de Asistencia Multiactor del Plantel | Mensual |
| [CU-REP-06](squad-5-secretaria-y-portal-web/cu-rep-06.md) | [RF-64](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-64.md) | Exportación de Datos en Formatos Estándar Abiertos (PDF y Excel SIAGIE) | Media |
| [CU-PUB-01](squad-5-secretaria-y-portal-web/cu-pub-01.md) | [RF-69](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-69.md) | Cartelera Digital y Publicación de Comunicados Institucionales | Alta |
| [CU-PUB-02](squad-5-secretaria-y-portal-web/cu-pub-02.md) | [RF-70](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-70.md) | Publicación y Consulta del Calendario Cívico y Escolar Interactivo | Alta |
| [CU-PUB-03](squad-5-secretaria-y-portal-web/cu-pub-03.md) | [RF-71](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-71.md) | Navegación Pública en Portal Institucional Responsivo y Accesible | Muy Alta |
| [CU-PUB-04](squad-5-secretaria-y-portal-web/cu-pub-04.md) | [RF-84](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-84.md) | Gestor de Noticias Institucionales con Editor, Galería y Publicación Programada | Media (Varias veces por semana) |
| [CU-PUB-05](squad-5-secretaria-y-portal-web/cu-pub-05.md) | [RF-85](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-85.md) | Publicación en la Página Oficial de Facebook y Feed Integrado en el Portal | Media |
| [CU-TRA-01](squad-5-secretaria-y-portal-web/cu-tra-01.md) | [RF-86](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-86.md) | Mesa de Partes Virtual para Solicitudes, Consultas y Quejas | Alta |
| [CU-TRA-02](squad-5-secretaria-y-portal-web/cu-tra-02.md) | [RF-87](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-87.md) | Solicitud y Emisión Rápida de Certificados y Constancias en Línea | Alta (Picos a fin de año y en traslados) |
| [CU-REP-07](squad-5-secretaria-y-portal-web/cu-rep-07.md) | [RF-88](../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-88.md) | Generación de Archivos de Carga para el SIAGIE con Validación y Control de Envíos | Bimestral (Al cierre de cada periodo) |

---

## 4. Trazabilidad con Requisitos y Arquitectura

* 📁 [Requisitos Funcionales por Squads](../requisitos-funcionales/requisitos-funcionales.md)
* 📁 [Arquitectura y Contratos API por Squads](../../03-arquitectura-y-diseno/indice-arquitectura-sdd.md)
* 📄 [Documento Maestro de Arquitectura (SAD)](../../03-arquitectura-y-diseno/arquitectura-sistema.md)
