# Plan Maestro de Arquitectura, Dominio, Rutas, Pantallas y Auditoría Técnica del Sistema

**Proyecto:** Sistema de Gestión Escolar — Planteles de Aplicación "Guamán Poma de Ayala" (UNSCH)  
**Servicio Social Universitario:** IS-480 (2026-II)  
**Propósito del Documento:** Mapa integral de contexto funcional (89 RF y 89 CU), jerarquía modular (M1–M13), directivas de diseño UI/UX, arquitectura objetivo de rutas y pantallas en Next.js 15 (App Router), matriz relacional E2E, auditoría técnica exhaustiva del estado actual (Base de Datos, Migraciones, Backend REST y Residuos) y contratos anti-alucinación para agentes de IA.

> [!IMPORTANT]
> **Orden de lectura estructurado para Agentes de IA y Arquitectos:**
> 1. **Contexto y Dominio (Secciones I y II):** Primero se establecen el estado de ramas Git, los **89 Requisitos Funcionales (`RF-01` al `RF-89`)**, los **89 Casos de Uso (`CU-01` al `CU-89`)** y su **Consolidación Jerárquica** por Squad y Módulo (`M1` al `M13`).
> 2. **Sistema de Diseño y Arquitectura Objetivo (Secciones III, IV y V):** Se definen las reglas visuales (`landing-design-guardian` y `shadcn/ui`), el **Mapa de Rutas Propuestas** y el desglose de **Pantallas Físicas vs. Vistas Operativas** (20 `page.tsx` actuales → 37 pantallas operativas).
> 3. **Visión y Auditoría Técnica del Estado Actual (Secciones VI, VII y VIII):** Se audita la conexión **BD – Backend – Frontend** por pantalla, el **inventario físico completo de la Base de Datos (16 migraciones, 66 objetos SQL, funciones RLS) y los 118 endpoints del Backend**, más los **Residuos y Elementos Fantasma**.
> 4. **Blindaje Anti-Alucinación para IA (Sección IX):** Contratos técnicos obligatorios (`withTenant`, sobre HTTP ADR-005, cifrado Ley 29733), catálogo exacto de los **12 Roles (`rol_usuario_enum`) y 20 Permisos (`permisos_core`)**, límites **Out-of-Scope** prohibidos, protocolo de transición UI (`PrimeReact 10.9.9` ↔ `shadcn/ui`) y diccionario de equivalencia entre endpoints conceptuales y rutas reales.

## Índice de Contenidos

1. [I. Estado de Ramas, Requisitos Funcionales y Casos de Uso](#i-estado-de-ramas-requisitos-funcionales-y-casos-de-uso)
2. [II. Consolidación Jerárquica (Módulo → Submódulo → CU → RF)](#ii-consolidación-jerárquica-módulo--submódulo--cu--rf)
3. [III. Diseño y Sistema de Componentes (UI/UX)](#iii-diseño-y-sistema-de-componentes-uiux)
4. [IV. Rutas Propuestas para la Implementación Total](#iv-rutas-propuestas-para-la-implementación-total)
5. [V. Pantallas Propuestas a Base de las Rutas](#v-pantallas-propuestas-a-base-de-las-rutas)
6. [VI. Estado Actual Relacional (BD – Backend – Frontend)](#vi-estado-actual-relacional-bd--backend--frontend)
7. [VII. Auditoría Técnica Completa del Estado Actual (Base de Datos, Migraciones, Backend y Frontend)](#vii-auditoría-técnica-completa-del-estado-actual-base-de-datos-migraciones-backend-y-frontend)
8. [VIII. Residuos y Elementos sin Conexión (Fantasmas)](#viii-residuos-y-elementos-sin-conexión-fantasmas)
9. [IX. Reglas Inquebrantables y Contratos Anti-Alucinación para Agentes de IA](#ix-reglas-inquebrantables-y-contratos-anti-alucinación-para-agentes-de-ia)

---

## I. Estado de Ramas, Requisitos Funcionales y Casos de Uso

### 1. Estado de la Rama `dev` y Verificación de Merges

1. **Sincronización:** La rama `dev` local está completamente al día con `origin/dev` y con el árbol de trabajo limpio (`working tree clean`).
2. **Ramas integradas:**
   - Todas las ramas de características y sprints (`feat/rama-tich`, `feat/landing-secciones`, `codex/core-sprint-3` al `codex/sprint8-*`) ya se encuentran **completamente fusionadas en `dev`**.
   - Las únicas ramas remotas no unificadas son ramas auxiliares de trabajo previo (`chore/saas-tenant-foundation` y `claude/quirky-feynman-2mt29e`).
3. **Relación con `main`:**
   - `dev` contiene **73 commits por delante de `main`**, integrando todo el trabajo reciente de los 5 squads (Supabase en vivo, M8 Calificaciones, Kiosco QR, Dashboards y Portal).
   - Conforme a la política GitFlow ([`AGENTS.md`](../../00-gobernanza-y-alcance/directivas-agentes-y-squads.md)), la rama `main` es de producción/blindada y solo recibe merge desde `dev` tras alcanzar el hito de sustentación o despliegue oficial autorizado por el Líder de Proyecto.
4. **Verificación de salud:**
   - **Backend:** `npm run build` compiló con éxito (`0 errores`).
   - **Frontend:** `npm run lint` pasó con `0 errores` (4 advertencias de imports no utilizados).

---

### 2. Tabla Maestra de Requisitos Funcionales (`RF-01` al `RF-89`)

Fuente canónica: [`docs/requirements/matriz-rf-arquitectura.md`](../../02-ingenieria-requisitos/trazabilidad/matriz-rf-arquitectura.md) y [`D - Base 1 - 01092026/Fase 2/Requisitos Funcionales/`](../../02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md).

| RF | Nombre del Requisito Funcional | Mód. | Squad | Módulo Backend | Datos / Persistencia |
|:---|:---|:---:|:---:|:---|:---|
| **RF-01** | Autenticación Segura de Usuarios mediante Credenciales Institucionales | M1 | S1 | `auth` | `usuarios`, `sesiones_usuario` |
| **RF-02** | Cierre de Sesión Seguro y Terminación Automática por Inactividad | M1 | S1 | `auth` | `sesiones_usuario`, Redis (jti revocados) |
| **RF-03** | Restablecimiento Asistido de Contraseñas de Acceso | M1 | S1 | `auth` | `enlaces_acceso` |
| **RF-04** | Control de Privilegios y Acceso Basado en Roles (RBAC) | M1 | S1 | `auth` | `roles`, `usuario_roles`, `permisos_core` |
| **RF-05** | Registro y Alta Formal de Cuentas de Personal Institucional | M2 | S1 | `administration` | `personas`, `usuarios`, `enlaces_acceso` |
| **RF-06** | Importación Masiva de Usuarios desde Archivos Excel / CSV | M2 | S1 | `administration` | `personas`, `usuarios` |
| **RF-07** | Gestión de Sedes y Planteles Escolares Multi-Tenant | M2 | S1 | `administration` | `instituciones`, `sedes` |
| **RF-08** | Directorio Escolar y Búsqueda Rápida de Personal | M2 | S1 | `administration` | `personas`, `usuarios` |
| **RF-09** | Gestión de Perfil Personal y Cambio Autónomo de Credenciales | M2 | S1 | `administration` | `usuarios` |
| **RF-10** | Parametrización del Año Lectivo y Calendario Escolar | M3 | S1 | `administration` | `anios_lectivos`, `dias_no_lectivos` |
| **RF-11** | Apertura, Parametrización y Cierre de Periodos Académicos | M3 | S1 | `administration` | `periodos_academicos` |
| **RF-12** | Estructuración de Niveles Educativos, Grados y Secciones | M3 | S1 | `administration` | `grados_secciones` |
| **RF-13** | Definición de Escalas de Calificación Institucionales (Dual CNEB) | M3 | S1 | `administration` | `escalas_calificacion`, `rangos_escala` |
| **RF-14** | Parámetros Globales del Sistema y Membretes Institucionales | M3 | S1 | `administration` | `configuracion_institucional` |
| **RF-15** | Registro, Filiación y Actualización del Padrón de Estudiantes | M4 | S2 | `academics` | `personas`, `matriculas` |
| **RF-16** | Matrícula Escolar y Asignación de Estudiantes a Secciones | M4 | S2 | `academics` | `matriculas`, `grados_secciones` |
| **RF-17** | Catálogo Curricular y Planes de Estudio oficiales según CNEB | M4 | S2 | `academics` | `cursos`, `competencias`, `plan_estudios` |
| **RF-18** | Asignación y Distribución de Carga Lectiva Docente | M4 | S2 | `academics` | `carga_lectiva` |
| **RF-19** | Consulta y Generación de Nóminas Oficiales de Aula | M4 | S2 | `academics` | `matriculas` |
| **RF-20** | Registro Ordinario de Asistencia Escolar en el Aula | M5 | S2 | `attendance` | `asistencias_alumnos` |
| **RF-21** | Registro de Ingreso Físico en Modo Kiosco de Portería | M5 | S2 | `attendance` | `asistencias_alumnos` |
| **RF-22** | Gestión y Justificación Formal de Inasistencias y Tardanzas | M5 | S2 | `attendance` | `asistencias_alumnos` |
| **RF-23** | Consolidación y Consulta del Récord de Asistencia por Estudiante | M5 | S2 | `attendance` | `asistencias_alumnos` |
| **RF-24** | Detección y Generación de Alertas por Ausentismo Crónico | M5 | S2 | `attendance` | `asistencias_alumnos` |
| **RF-25** | Kiosco de Portería Resiliente con Modo Desconectado (Offline-First) | M5 | S2 | `attendance` | IndexedDB (cliente) + `asistencias_alumnos` |
| **RF-26** | Generación y Emisión Masiva de Carnés Escolares con Código QR/Barras | M5 | S2 | `attendance` | `carnes_escolares` |
| **RF-27** | Toma Rápida en App Móvil y Difusión en Tiempo Real (WebSockets) | M5 | S2 | `attendance` | `asistencias_alumnos`, WebSocket |
| **RF-28** | Registro Diario de Jornada y Permanencia de Practicantes EPIS-UNSCH | M6 | S2 | `staff_tracking` | `asistencias_practicantes` |
| **RF-29** | Asignación de Docente Guía y Asesor Institucional | M6 | S2 | `staff_tracking` | `asistencias_practicantes` |
| **RF-30** | Cómputo Acumulado de Horas Efectivas de Prácticas Universitarias | M6 | S2 | `staff_tracking` | `asistencias_practicantes` |
| **RF-31** | Emisión de Fichas Oficiales de Prácticas para la UNSCH | M6 | S2 | `staff_tracking` | `asistencias_practicantes` |
| **RF-32** | Registro y Marcación de Horas Lectivas de Docentes Contratados | M7 | S2 | `staff_tracking` | `asistencias_docentes` |
| **RF-33** | Registro de Justificaciones y Reprogramación de Clases Docentes | M7 | S2 | `staff_tracking` | `justificaciones_docentes` |
| **RF-34** | Consolidación Mensual de Cumplimiento de Horas Lectivas Dictadas | M7 | S2 | `staff_tracking` | `horas_docentes_mensual` |
| **RF-35** | Supervisión y Monitoreo de Cobertura y Puntualidad de Clases | M7 | S2 | `staff_tracking` | `supervision_clases` |
| **RF-36** | Parametrización de Rúbricas y Evaluaciones por Asignatura | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-37** | Ingreso, Edición y Publicación de Calificaciones en Tiempo Real | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-38** | Planilla Ágil de Notas en Modo Matriz Rápida ("Modo Excel / Teclado") | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-39** | Asistente de Conclusiones Descriptivas Sugeridas por Logro (MINEDU) | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-40** | Colaboración Supervisada de Practicantes en el Registro de Notas | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-41** | Cálculo Automatizado de Promedios Parciales, Bimestrales y Finales | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-42** | Cierre Oficial de Periodo Académico y Bloqueo de Modificación | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-43** | Flujo Extraordinario de Rectificación de Notas | M8 | S3 | Servicio M8 | `squad3.grade_audit_history` |
| **RF-44** | Consulta Inmediata y Transparente de Calificaciones para Estudiantes | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-45** | Llenado Asistido con Auto-Guardado y Debounce en Segundo Plano | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-46** | Motor de Conversión Escala Vigesimal (0-20) a Literal CNEB (AD, A, B, C) | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-47** | Generación de Mapa de Calor de Rendimiento Académico por Sección | M9 | S4 | `analytics` | `vm_rendimiento_seccion` |
| **RF-48** | Generación de Mapa de Calor de Asistencia y Puntualidad | M9 | S4 | `analytics` | `vm_asistencia_mensual` |
| **RF-49** | Mapas de Calor Interactivos con Navegación a Detalle (Drill-Down) | M9 | S4 | `analytics` | `vm_rendimiento_seccion` |
| **RF-50** | Análisis Gráfico Comparativo de Rendimiento entre Secciones | M9 | S4 | `analytics` | `vm_rendimiento_seccion` |
| **RF-51** | Detección Visual de Asignaturas con Mayor Índice de Riesgo | M9 | S4 | `analytics` | `vm_rendimiento_seccion` |
| **RF-52** | Tablero de Control Ejecutivo de Indicadores Clave para Dirección | M10 | S4 | `analytics` | Vistas agregadas `vm_*` |
| **RF-53** | Tablero de Control Curricular y Cumplimiento para Coordinación | M10 | S4 | `analytics` | Vistas agregadas `vm_*` |
| **RF-54** | Tablero de Resumen Pedagógico y Clases Diarias para el Docente | M10 | S4 | `analytics` | Vistas agregadas `vm_*` |
| **RF-55** | Generación Automatizada de Alertas de Deserción y Repitencia | M10 | S4 | `analytics` | Vistas de riesgo `vm_*` |
| **RF-56** | Ficha Integral y Radiografía Escolar 360° del Estudiante en 1 Clic | M10 | S4 | `analytics` | Vistas integradas `vm_*` |
| **RF-57** | Tablero de Seguimiento, Impacto y Acreditación del SSU (IS-480) | M10 | S4 | `ssu_impact` | `metricas_impacto_ssu` |
| **RF-58** | Generador de Reportes de Diagnóstico Integral para Consejos Académicos | M10 | S4 | `analytics` | Vistas agregadas `vm_*` |
| **RF-59** | Emisión Oficial de Boletas de Información Escolar / Libretas en PDF | M11 | S5 | `document_crypto` | `documentos_emitidos` |
| **RF-60** | Verificación Pública Criptográfica mediante Hash SHA-256 y Código QR | M11 | S5 | `document_crypto` | `documentos_emitidos` |
| **RF-61** | Generación del Cuadro de Mérito y Puestos de Honor Institucionales | M11 | S5 | `document_crypto` | `cuadros_merito` |
| **RF-62** | Emisión y Descarga del Registro Auxiliar Oficial y Actas Finales | M11 | S5 | `document_crypto` | `documentos_emitidos` |
| **RF-63** | Reportes Consolidados de Asistencia Multiactor del Plantel | M11 | S5 | `document_crypto` | `asistencias_alumnos` |
| **RF-64** | Exportación de Datos en Formatos Estándar Abiertos (PDF y Excel SIAGIE) | M11 | S5 | `document_crypto` | `exportaciones_siagie` |
| **RF-65** | Registro Inmutable de Auditoría de Eventos y Seguridad | M12 | S1 | `administration` | `logs_auditoria` (cadena hash) |
| **RF-66** | Trazabilidad Histórica de Modificaciones en Notas y Asistencias | M12 | S1 | `administration` | `logs_auditoria`, `grade_audit_history` |
| **RF-67** | Módulo de Búsqueda y Monitoreo de Bitácoras de Auditoría | M12 | S1 | `administration` | `logs_auditoria` |
| **RF-68** | Cumplimiento y Protección de Datos Personales (Ley N.° 29733) | M12 | S1 | `administration` | `personas` (cifrado + hash ciego) |
| **RF-69** | Cartelera Digital y Publicación de Comunicados Institucionales | M13 | S5 | `portal` | `comunicados_cartelera` |
| **RF-70** | Publicación y Consulta del Calendario Cívico y Escolar Interactivo | M13 | S5 | `portal` | `dias_no_lectivos` |
| **RF-71** | Portal Informativo Institucional y Normas de Convivencia Escolar | M13 | S5 | `portal` | Páginas estáticas `app/(landing)` |
| **RF-72** | Modificación de Datos y Baja Lógica de Usuarios del Plantel | M2 | S1 | `administration` | `usuarios`, `personas` |
| **RF-73** | Reasignación Dinámica de Roles y Jerarquías del Personal | M2 | S1 | `administration` | `usuario_roles` |
| **RF-74** | Conformidad y Validación Periódica de Horas por el Docente Tutor | M6 | S2 | `staff_tracking` | `asistencias_practicantes` |
| **RF-75** | Cuenta del Apoderado con Vínculo Verificado y Consentimiento | M2 | S1 | `administration` | `fichas_apoderados_verificados` |
| **RF-76** | Centro de Notificaciones Internas y por Correo Electrónico | M2 | S1 | `administration` | `notificaciones`, `envios_correo` |
| **RF-77** | Aviso Automático de Inasistencias y Tardanzas al Apoderado | M5 | S2 | `attendance` | `avisos_inasistencia` |
| **RF-78** | Importación Masiva de Estudiantes desde Nóminas Excel (SIAGIE) | M4 | S2 | `academics` | `importaciones_nomina` |
| **RF-79** | Programación de Tareas, Exámenes y Actividades Evaluativas | M8 | S3 | Servicio M8 | `actividades_evaluativas` |
| **RF-80** | Carga Masiva de Calificaciones desde Plantilla Excel Precargada | M8 | S3 | Servicio M8 | `importaciones_notas` |
| **RF-81** | Control de Plazos de Registro de Notas y Alertas Escalonadas | M8 | S3 | Servicio M8 | `plazos_registro_notas` |
| **RF-82** | Consulta de Notas, Tareas y Exámenes por el Apoderado | M8 | S3 | Servicio M8 | `squad3.gradebooks` |
| **RF-83** | Tablero de Cumplimiento y Puntualidad del Registro de Notas | M10 | S4 | `analytics` | `plazos_registro_notas` |
| **RF-84** | Gestor de Noticias Institucionales con Editor y Galería | M13 | S5 | `portal` | `noticias`, `noticias_galeria` |
| **RF-85** | Publicación en Facebook y Feed Integrado en el Portal | M13 | S5 | `portal` | `integraciones_redes` |
| **RF-86** | Mesa de Partes Virtual para Solicitudes, Consultas y Quejas | M11 | S5 | `secretaria` | `expedientes_mesa_partes` |
| **RF-87** | Solicitud y Emisión Rápida de Certificados y Constancias en Línea | M11 | S5 | `secretaria` | `solicitudes_certificado` |
| **RF-88** | Generación de Archivos de Carga SIAGIE con Validación y Control | M11 | S5 | `secretaria` | `exportaciones_siagie` |
| **RF-89** | Agenda de Citas entre Apoderados y Tutores o Docentes | M10 | S4 | `analytics` | `citas_apoderados` |

---

### 3. Tabla Maestra de Casos de Uso (`CU-01` al `CU-89`)

Fuente canónica: [`D - Base 1 - 01092026/Fase 2/Casos de uso/README.md`](../../02-ingenieria-requisitos/casos-de-uso/readme.md) y carpetas de casos de uso por squad.

| ID Caso de Uso | RF Asociado | Título Oficial del Caso de Uso | Squad Responsable | Frecuencia de Ejecución |
|:---|:---:|:---|:---:|:---|
| **CU-SEG-01** | RF-01 | Iniciar Sesión en la Plataforma | Squad 1 (Core) | Muy Alta (Múltiples veces por día) |
| **CU-SEG-02** | RF-02 | Cierre de Sesión Seguro y Terminación por Inactividad | Squad 1 (Core) | Alta (Final de jornada o cambio de turno) |
| **CU-SEG-03** | RF-03 | Restablecimiento Asistido de Contraseñas de Acceso | Squad 1 (Core) | Media |
| **CU-SEG-04** | RF-04 | Control de Privilegios y Acceso Basado en Roles (RBAC) | Squad 1 (Core) | Baja (Configuración inicial o cambios) |
| **CU-USR-01** | RF-05 | Registro y Alta Formal de Personal Institucional | Squad 1 (Core) | Media |
| **CU-USR-02** | RF-06 | Importación Masiva de Usuarios desde Archivos Excel / CSV | Squad 1 (Core) | Baja (Inicio de año escolar) |
| **CU-USR-03** | RF-07 | Gestión de Sedes y Planteles Escolares Multi-Tenant | Squad 1 (Core) | Muy Baja (Configuración inicial) |
| **CU-USR-04** | RF-08 | Directorio Escolar y Búsqueda Rápida de Personal | Squad 1 (Core) | Alta |
| **CU-USR-05** | RF-09 | Gestión de Perfil Personal y Cambio Autónomo de Contraseña | Squad 1 (Core) | Baja |
| **CU-USR-06** | RF-72 | Modificación de Datos y Baja Lógica de Usuarios del Plantel | Squad 1 (Core) | Media |
| **CU-USR-07** | RF-73 | Reasignación Dinámica de Roles y Jerarquías del Personal | Squad 1 (Core) | Baja (Inicio de año lectivo) |
| **CU-INS-01** | RF-10 | Parametrización del Año Lectivo y Calendario Escolar | Squad 1 (Core) | Baja (Anual) |
| **CU-INS-02** | RF-11 | Apertura, Parametrización y Cierre de Periodos Académicos | Squad 1 (Core) | Media (4 veces al año en bimestres) |
| **CU-INS-03** | RF-12 | Estructuración de Niveles Educativos, Grados y Secciones | Squad 1 (Core) | Baja |
| **CU-INS-04** | RF-13 | Definición de Escalas de Calificación Institucionales | Squad 1 (Core) | Muy Baja |
| **CU-INS-05** | RF-14 | Parámetros Globales del Sistema y Membretes Institucionales | Squad 1 (Core) | Baja |
| **CU-AUD-01** | RF-65 | Registro Inmutable de Auditoría de Eventos y Seguridad | Squad 1 (Core) | Constante (En cada petición sensible) |
| **CU-AUD-02** | RF-66 | Trazabilidad Histórica de Modificaciones en Notas y Asistencias | Squad 1 (Core) | Muy Alta (Cada guardado de notas/asistencia) |
| **CU-AUD-03** | RF-67 | Módulo de Búsqueda y Monitoreo de Bitácoras de Auditoría | Squad 1 (Core) | Media |
| **CU-AUD-04** | RF-68 | Cumplimiento y Protección de Datos Personales (Ley 29733) | Squad 1 (Core) | Baja |
| **CU-USR-08** | RF-75 | Cuenta del Apoderado con Vínculo Verificado y Consentimiento | Squad 1 (Core) | Alta (Inicio del año escolar) |
| **CU-USR-09** | RF-76 | Centro de Notificaciones Internas y por Correo Electrónico | Squad 1 (Core) | Constante |
| **CU-ACD-01** | RF-15 | Registro, Filiación y Actualización de Ficha de Estudiante | Squad 2 (Matrícula) | Alta (Periodos de matrícula) |
| **CU-ACD-02** | RF-16 | Matrícula Escolar y Asignación de Estudiantes a Secciones | Squad 2 (Matrícula) | Alta (Fase de matrícula) |
| **CU-ACD-03** | RF-17 | Catálogo Curricular y Planes de Estudio oficiales según CNEB | Squad 2 (Matrícula) | Baja |
| **CU-ACD-04** | RF-18 | Asignación y Distribución de Carga Lectiva Docente | Squad 2 (Matrícula) | Media |
| **CU-ACD-05** | RF-19 | Consulta y Generación de Nóminas Oficiales de Aula | Squad 2 (Matrícula) | Alta |
| **CU-AST-01** | RF-20 | Registro Ordinario de Asistencia Escolar en el Aula | Squad 2 (Asistencia) | Diaria (Inicio de jornada escolar) |
| **CU-AST-02** | RF-21 | Registro de Ingreso Físico en Modo Kiosco de Portería | Squad 2 (Asistencia) | Muy Alta (Pico matutino de 7:15 a 8:00 AM) |
| **CU-AST-03** | RF-22 | Gestión y Justificación Formal de Inasistencias y Tardanzas | Squad 2 (Asistencia) | Media |
| **CU-AST-04** | RF-23 | Consolidación y Consulta del Récord de Asistencia por Estudiante | Squad 2 (Asistencia) | Alta |
| **CU-AST-05** | RF-24 | Detección y Generación de Alertas por Ausentismo Crónico | Squad 2 (Asistencia) | Diaria (Al consolidar la jornada) |
| **CU-AST-06** | RF-25 | Operar Kiosco en Modo Offline-First y Sincronización Diferida | Squad 2 (Asistencia) | Alta (Cortes de conectividad en puerta) |
| **CU-AST-07** | RF-26 | Generación y Emisión Masiva de Carnés con Código QR Criptográfico | Squad 2 (Asistencia) | Baja (Inicio del año escolar) |
| **CU-AST-08** | RF-27 | Toma Rápida en App Móvil y Difusión en Tiempo Real vía WS | Squad 2 (Asistencia) | Diaria (Primera hora pedagógica) |
| **CU-PRA-01** | RF-28 | Registro Diario de Jornada de Practicantes EPIS-UNSCH | Squad 2 (Asistencia) | Diaria (Entrada y salida de turno) |
| **CU-PRA-02** | RF-29 | Asignación de Docente Guía y Asesor Institucional | Squad 2 (Asistencia) | Baja (Inicio de semestre universitario) |
| **CU-PRA-03** | RF-30 | Cómputo Acumulado de Horas Efectivas de Prácticas | Squad 2 (Asistencia) | Alta |
| **CU-PRA-04** | RF-31 | Emisión de Fichas Oficiales de Prácticas para la UNSCH | Squad 2 (Asistencia) | Baja (Cierre de semestre universitario) |
| **CU-DOC-01** | RF-32 | Registro y Marcación de Horas de Docentes Contratados | Squad 2 (Asistencia) | Diaria (Por bloque de clase) |
| **CU-DOC-02** | RF-33 | Justificación y Reprogramación de Clases Docentes | Squad 2 (Asistencia) | Media |
| **CU-DOC-03** | RF-34 | Consolidación Mensual de Horas Lectivas Dictadas | Squad 2 (Asistencia) | Mensual |
| **CU-DOC-04** | RF-35 | Supervisión y Monitoreo de Cobertura y Puntualidad Docente | Squad 2 (Asistencia) | Diaria / Continua |
| **CU-PRA-05** | RF-74 | Conformidad y Validación Periódica de Horas por Docente Tutor | Squad 2 (Asistencia) | Semanal |
| **CU-AST-09** | RF-77 | Aviso Automático de Inasistencias y Tardanzas al Apoderado | Squad 2 (Asistencia) | Diaria (Al cierre del turno de portería) |
| **CU-ACD-06** | RF-78 | Importación Masiva de Estudiantes desde Nóminas SIAGIE | Squad 2 (Matrícula) | Baja (Inicio del año lectivo) |
| **CU-NOT-01** | RF-36 | Parametrización de Rúbricas y Evaluaciones por Asignatura | Squad 3 (Notas) | Media (Inicio de cada periodo) |
| **CU-NOT-02** | RF-37 | Ingreso, Edición y Publicación de Calificaciones en Tiempo Real | Squad 3 (Notas) | Muy Alta |
| **CU-NOT-03** | RF-38 | Planilla Ágil de Notas en Modo Matriz Rápida ('Modo Excel') | Squad 3 (Notas) | Muy Alta (Cierre de evaluaciones) |
| **CU-NOT-04** | RF-39 | Banco de Conclusiones Descriptivas Sugeridas por Logro (MINEDU) | Squad 3 (Notas) | Alta (Cierre de bimestre) |
| **CU-NOT-05** | RF-40 | Colaboración Supervisada de Practicantes en el Registro de Notas | Squad 3 (Notas) | Media |
| **CU-NOT-06** | RF-41 | Cálculo Automatizado de Promedios Parciales, Bimestrales y Finales | Squad 3 (Notas) | Automática e instantánea |
| **CU-NOT-07** | RF-42 | Cierre Oficial de Periodo Académico y Bloqueo de Modificación | Squad 3 (Notas) | Media (4 veces por año) |
| **CU-NOT-08** | RF-43 | Flujo de Solicitud y Aprobación de Rectificación de Notas | Squad 3 (Notas) | Baja (Casos excepcionales) |
| **CU-NOT-09** | RF-44 | Consulta Inmediata y Transparente de Calificaciones para Alumnos | Squad 3 (Notas) | Alta |
| **CU-NOT-10** | RF-45 | Llenado Asistido con Auto-Guardado en Segundo Plano (Debounce 400ms) | Squad 3 (Notas) | Constante durante la edición |
| **CU-NOT-11** | RF-46 | Motor de Conversión Escala Vigesimal a Literal CNEB | Squad 3 (Notas) | Muy Alta |
| **CU-NOT-12** | RF-79 | Programación de Tareas, Exámenes y Actividades con Calendario | Squad 3 (Notas) | Alta (Semanal) |
| **CU-NOT-13** | RF-80 | Carga Masiva de Calificaciones desde Plantilla Excel Precargada | Squad 3 (Notas) | Alta (Cierre de evaluaciones) |
| **CU-NOT-14** | RF-81 | Control de Plazos de Registro de Notas y Alertas Escalonadas | Squad 3 (Notas) | Diaria (Proceso programado) |
| **CU-NOT-15** | RF-82 | Consulta de Notas, Tareas y Exámenes por el Apoderado | Squad 3 (Notas) | Alta |
| **CU-MAP-01** | RF-47 | Visualizar Mapa de Calor de Rendimiento Académico por Sección | Squad 4 (Analítica) | Media (Cierre de bimestre) |
| **CU-MAP-02** | RF-48 | Visualizar Mapa de Calor de Asistencia y Puntualidad | Squad 4 (Analítica) | Semanal / Mensual |
| **CU-MAP-03** | RF-49 | Navegación Interactiva en Mapas con Zoom 'Drill-Down' | Squad 4 (Analítica) | Alta durante análisis pedagógico |
| **CU-MAP-04** | RF-50 | Análisis Gráfico Comparativo de Rendimiento entre Secciones | Squad 4 (Analítica) | Media |
| **CU-MAP-05** | RF-51 | Detección Visual de Asignaturas con Mayor Índice de Riesgo | Squad 4 (Analítica) | Media |
| **CU-DSH-01** | RF-52 | Tablero de Control Ejecutivo de Indicadores para Dirección | Squad 4 (Analítica) | Diaria |
| **CU-DSH-02** | RF-53 | Tablero de Control Curricular y Cumplimiento para Coordinación | Squad 4 (Analítica) | Diaria / Semanal |
| **CU-DSH-03** | RF-54 | Tablero de Resumen Pedagógico y Clases Diarias para el Docente | Squad 4 (Analítica) | Diaria (Al iniciar sesión) |
| **CU-DSH-04** | RF-55 | Generación Automatizada de Alertas de Deserción y Repitencia | Squad 4 (Analítica) | Semanal / Fin de bimestre |
| **CU-DSH-05** | RF-56 | Ficha Integral y Radiografía Escolar 360° del Estudiante en 1 Clic | Squad 4 (Analítica) | Alta (Atención a padres / tutoría) |
| **CU-DSH-06** | RF-57 | Tablero de Seguimiento, Impacto y Acreditación del SSU (IS-480) | Squad 4 (Analítica) | Semanal / Cierre de ciclo |
| **CU-DSH-07** | RF-58 | Reportes de Diagnóstico Integral para Consejos Académicos | Squad 4 (Analítica) | Bimestral |
| **CU-DSH-08** | RF-83 | Tablero de Cumplimiento y Puntualidad del Registro de Notas | Squad 4 (Analítica) | Semanal / Cierre de periodo |
| **CU-DSH-09** | RF-89 | Agenda de Citas entre Apoderados y Tutores o Docentes | Squad 4 (Analítica) | Media |
| **CU-REP-01** | RF-59 | Emisión Oficial de Boletas de Información Escolar en PDF | Squad 5 (Secretaría) | Bimestral / Anual |
| **CU-REP-02** | RF-60 | Verificación Pública Criptográfica de Documentos (SHA-256 + QR) | Squad 5 (Secretaría) | Alta |
| **CU-REP-03** | RF-61 | Generación del Cuadro de Mérito y Puestos de Honor | Squad 5 (Secretaría) | Bimestral / Anual |
| **CU-REP-04** | RF-62 | Emisión y Descarga del Registro Auxiliar Oficial y Actas Finales | Squad 5 (Secretaría) | Bimestral / Fin de año |
| **CU-REP-05** | RF-63 | Reportes Consolidados de Asistencia Multiactor del Plantel | Squad 5 (Secretaría) | Mensual |
| **CU-REP-06** | RF-64 | Exportación de Datos en Formatos Estándar (PDF y Excel SIAGIE) | Squad 5 (Secretaría) | Media |
| **CU-PUB-01** | RF-69 | Cartelera Digital y Publicación de Comunicados Institucionales | Squad 5 (Portal) | Alta |
| **CU-PUB-02** | RF-70 | Publicación y Consulta del Calendario Cívico y Escolar Interactivo | Squad 5 (Portal) | Alta |
| **CU-PUB-03** | RF-71 | Navegación Pública en Portal Institucional Responsivo y Accesible | Squad 5 (Portal) | Muy Alta |
| **CU-PUB-04** | RF-84 | Gestor de Noticias Institucionales con Editor y Publicación Programada | Squad 5 (Portal) | Media |
| **CU-PUB-05** | RF-85 | Publicación en Página Oficial de Facebook y Feed en el Portal | Squad 5 (Portal) | Media |
| **CU-TRA-01** | RF-86 | Mesa de Partes Virtual para Solicitudes, Consultas y Quejas | Squad 5 (Secretaría) | Alta |
| **CU-TRA-02** | RF-87 | Solicitud y Emisión Rápida de Certificados y Constancias en Línea | Squad 5 (Secretaría) | Alta (Picos de matrícula y traslados) |
| **CU-REP-07** | RF-88 | Generación de Archivos de Carga para SIAGIE con Validación | Squad 5 (Secretaría) | Bimestral (Cierre de periodo) |

---

## II. Consolidación Jerárquica (Módulo → Submódulo → CU → RF)

A continuación se presenta la consolidación jerárquica y estructurada de todo el sistema organizada según el patrón:

> **Módulo (Sección de Negocio / Persistencia)** → **Submódulo (Pantalla / Ruta Frontend)** → **Casos de Uso (CU)** → **Requisitos Funcionales (RF)**

---

### Squad 1 — Core, Seguridad, Configuración Escolar y Auditoría

#### Módulo M1: Acceso, Autenticación y Seguridad
* **Sección de Datos:** Esquema `public` (`usuarios`, `sesiones_usuario`, `enlaces_acceso`, `roles`, Redis).
* **Módulo Backend:** `backend/src/modules/auth/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Portal de Login y Control de Sesión** | `/login`<br>*(SessionGate)* | **CU-SEG-01** Iniciar Sesión en la Plataforma | **RF-01** Autenticación Segura con Credenciales |
| | | **CU-SEG-02** Cierre de Sesión Seguro y Terminación por Inactividad | **RF-02** Terminación Automática de Sesión |
| **Autoservicio de Acceso y Recuperación** | `/recuperar-clave`<br>`/restablecer-clave` | **CU-SEG-03** Restablecimiento Asistido de Contraseñas | **RF-03** Recuperación Segura no Enumerativa |
| **Control de Privilegios y Permisos** | Transversal a todas las rutas *(RBAC Guard)* | **CU-SEG-04** Control de Acceso Basado en Roles (RBAC) | **RF-04** Matriz Dinámica de Roles y Permisos |

---

#### Módulo M2: Gestión de Personal, Usuarios, Familias y Avisos
* **Sección de Datos:** `personas`, `usuarios`, `usuario_roles`, `fichas_apoderados_verificados`, `notificaciones`, `envios_correo`.
* **Módulo Backend:** `backend/src/modules/administration/` (`users.routes.ts`, `guardians.routes.ts`, `notifications.service.ts`)

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Padrón de Personal y Altas** | `/intranet/usuarios`<br>*(Pestaña "Usuarios")* | **CU-USR-01** Registro y Alta Formal de Personal | **RF-05** Alta y Envío de Invitación |
| | | **CU-USR-02** Importación Masiva desde Excel / CSV | **RF-06** Carga Masiva y Validación por Lote |
| | | **CU-USR-04** Directorio Escolar y Búsqueda de Personal | **RF-08** Directorio y Búsqueda Rápida |
| | | **CU-USR-06** Modificación y Baja Lógica de Personal | **RF-72** Actualización de Datos y Baja Lógica |
| **Gestión Multi-Tenant / Sedes** | `/intranet/usuarios`<br>*(Pestaña "Sedes y Planteles")* | **CU-USR-03** Gestión de Sedes y Planteles Escolares | **RF-07** Sedes y Planteles Multi-Tenant |
| **Gestión de Mi Cuenta** | `/intranet/usuarios`<br>*(Pestaña "Mi perfil")* | **CU-USR-05** Gestión de Perfil y Cambio de Contraseña | **RF-09** Autogestión Autónoma de Credenciales |
| **Roles y Jerarquías** | `/intranet/usuarios`<br>*(Pestaña "Roles")* | **CU-USR-07** Reasignación Dinámica de Roles | **RF-73** Jerarquías y Roles de Personal |
| **Vínculo Familiar de Apoderados** | `/intranet/usuarios`<br>*(Pestaña "Apoderados")*<br>`/activar-apoderado` | **CU-USR-08** Cuenta del Apoderado con Vínculo Verificado | **RF-75** Vínculo Verificado y Consentimiento Ley 29733 |
| **Centro de Notificaciones** | `/intranet/usuarios`<br>*(Pestaña "Avisos")* | **CU-USR-09** Centro de Notificaciones y Correo | **RF-76** Avisos Internos y SMTP en Segundo Plano |

---

#### Módulo M3: Configuración Escolar e Institucional
* **Sección de Datos:** `anios_lectivos`, `periodos_academicos`, `grados_secciones`, `dias_no_lectivos`, `escalas_calificacion`.
* **Módulo Backend:** `backend/src/modules/administration/` (`school.routes.ts`)

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Año Lectivo y Calendario** | `/intranet/usuarios`<br>*(Pestaña "Año lectivo")* | **CU-INS-01** Parametrización del Año y Calendario | **RF-10** Año Lectivo y Días No Lectivos |
| **Periodos Académicos** | `/intranet/usuarios`<br>*(Pestaña "Año lectivo" / Periodos)* | **CU-INS-02** Apertura y Cierre de Periodos | **RF-11** Periodos Bimestrales/Trimestrales |
| **Estructura Educativa** | `/intranet/usuarios`<br>*(Pestaña "Año lectivo" / Grados)* | **CU-INS-03** Estructuración de Niveles, Grados y Secciones | **RF-12** Niveles, Grados, Secciones y Aforos |
| **Escalas Duales CNEB** | `/intranet/usuarios`<br>*(Pestaña "Año lectivo" / Escalas)* | **CU-INS-04** Definición de Escalas Institucionales | **RF-13** Escala Vigesimal y Literal CNEB |
| **Membrete y Parámetros** | `/intranet/usuarios`<br>*(Pestaña "Configuración")* | **CU-INS-05** Parámetros y Membretes Institucionales | **RF-14** Configuración Global y Escudos |

---

#### Módulo M12: Auditoría, Seguridad Inmutable y Ley N.° 29733
* **Sección de Datos:** `logs_auditoria` (Cadena Hash criptográfica inmutable), `personas` (índice ciego y cifrado AES-GCM).
* **Módulo Backend:** `backend/src/modules/administration/` (`audit.routes.ts`, `audit.service.ts`)

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Bitácora Criptográfica Inmutable** | `/intranet/usuarios`<br>*(Pestaña "Auditoría")* | **CU-AUD-01** Registro Inmutable de Auditoría | **RF-65** Trazabilidad Inmutable con Cadena Hash |
| | | **CU-AUD-02** Trazabilidad de Notas y Asistencias | **RF-66** Historial de Cambios en Calificaciones |
| | | **CU-AUD-03** Módulo de Búsqueda y Exportación | **RF-67** Filtros, Búsqueda y Exportación PDF |
| **Privacidad de Datos Personales** | Transversal a todas las consultas de personas | **CU-AUD-04** Cumplimiento de Protección de Datos | **RF-68** Cumplimiento Ley 29733 y Cifrado |

---

### Squad 2 — Matrícula y Asistencia

#### Módulo M4: Gestión Académica, Padrón y Matrícula
* **Sección de Datos:** `personas`, `matriculas`, `cursos`, `competencias`, `carga_lectiva`, `importaciones_nomina`.
* **Módulo Backend:** `backend/src/modules/academics/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Filiación de Estudiantes** | `/intranet/asistencia`<br>*(Pestaña "Estudiantes / Matrícula")* | **CU-ACD-01** Registro y Filiación de Estudiante | **RF-15** Padrón y Ficha de Filiación Escolar |
| **Matrícula y Secciones** | `/intranet/asistencia`<br>*(Pestaña "Estudiantes / Matrícula")* | **CU-ACD-02** Matrícula y Asignación de Sección | **RF-16** Asignación Formal de Grado y Sección |
| **Plan Curricular CNEB** | `/intranet/asistencia`<br>*(Pestaña "Planes Curriculares")* | **CU-ACD-03** Catálogo Curricular según CNEB | **RF-17** Planes de Estudio y Competencias |
| **Distribución de Carga Docente**| `/intranet/asistencia`<br>*(Pestaña "Carga Lectiva")* | **CU-ACD-04** Asignación de Carga Lectiva Docente | **RF-18** Horas Lectivas y Asignación de Aula |
| **Nóminas Oficiales de Aula** | `/intranet/asistencia`<br>*(Pestaña "Nóminas")* | **CU-ACD-05** Generación de Nóminas de Aula | **RF-19** Emisión de Nóminas Oficiales |
| **Carga Masiva SIAGIE** | `/intranet/asistencia`<br>*(Pestaña "Importar Nómina")* | **CU-ACD-06** Importación de Estudiantes SIAGIE | **RF-78** Importación Masiva desde Excel SIAGIE |

---

#### Módulo M5: Control de Asistencia Escolar y Kiosco Portería
* **Sección de Datos:** `asistencias_alumnos`, `carnes_escolares`, `avisos_inasistencia`, cliente `IndexedDB` (Offline).
* **Módulo Backend:** `backend/src/modules/attendance/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Asistencia en Aula y Móvil** | `/intranet/asistencia`<br>*(Pestaña "Asistencia Aula")* | **CU-AST-01** Registro Ordinario de Asistencia | **RF-20** Marcación Rápida en Aula |
| | | **CU-AST-03** Justificación de Inasistencias | **RF-22** Gestión y Justificación Formal |
| | | **CU-AST-04** Récord de Asistencia por Alumno | **RF-23** Historial Consolidado del Alumno |
| | | **CU-AST-05** Alertas por Ausentismo Crónico | **RF-24** Detección Temprana de Inasistencias |
| | | **CU-AST-08** Toma Rápida y WebSockets | **RF-27** Sincronización en Tiempo Real por WS |
| | | **CU-AST-09** Avisos Automáticos al Apoderado | **RF-77** Disparo de Mensajes al Apoderado |
| **Kiosco de Portería y Carnés** | `/intranet/asistencia`<br>*(Pestaña "Kiosco de Portería")* | **CU-AST-02** Registro Físico en Portería ('Wachiman') | **RF-21** Escaneo QR Óptico (< 200 ms) |
| | | **CU-AST-06** Kiosco Offline-First y Sincronización | **RF-25** Modo Desconectado en IndexedDB |
| | | **CU-AST-07** Emisión Masiva de Carnés Escolares | **RF-26** Carnés Escolares con QR Criptográfico |

---

#### Módulo M6: Control y Acreditación de Practicantes SSU IS-480
* **Sección de Datos:** `asistencias_practicantes`, `fichas_practicas_ssu`.
* **Módulo Backend:** `backend/src/modules/staff_tracking/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Jornada y Horas SSU** | `/intranet/asistencia`<br>*(Pestaña "Practicantes SSU")* | **CU-PRA-01** Marcación de Jornada de Practicantes | **RF-28** Registro de Entrada y Salida EPIS-UNSCH |
| | | **CU-PRA-02** Asignación de Docente Guía y Asesor | **RF-29** Vinculación con Tutor Académico |
| | | **CU-PRA-03** Cómputo Acumulado de Horas Efectivas | **RF-30** Contador de Horas para el IS-480 |
| | | **CU-PRA-04** Emisión de Fichas Oficiales UNSCH | **RF-31** Reportes Oficiales de Prácticas |
| | | **CU-PRA-05** Validación Semanal por el Tutor | **RF-74** Aprobación y Conformidad de Horas |

---

#### Módulo M7: Control de Jornada de Docentes Contratados
* **Sección de Datos:** `asistencias_docentes`, `justificaciones_docentes`, `supervision_clases`.
* **Módulo Backend:** `backend/src/modules/staff_tracking/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Cumplimiento y Horas Docente**| `/intranet/asistencia`<br>*(Pestaña "Jornada Docente")* | **CU-DOC-01** Marcación de Horas de Docentes | **RF-32** Control de Horas Dictadas |
| | | **CU-DOC-02** Justificación y Reprogramación | **RF-33** Reprogramación de Clases |
| | | **CU-DOC-03** Consolidación Mensual de Cumplimiento | **RF-34** Reporte Mensual de Horas Efectivas |
| | | **CU-DOC-04** Supervisión de Cobertura y Puntualidad | **RF-35** Monitoreo de Dictado de Asignaturas |

---

### Squad 3 — Calificaciones y Modo Excel

#### Módulo M8: Calificaciones, Evaluación y Planilla Ágil
* **Sección de Datos:** Esquema `squad3` (`gradebooks`, `grade_audit_history`, `conclusiones_descriptivas`, `actividades_evaluativas`).
* **Módulo Backend:** Servicio M8 (`backend/src/modules/grades/` o servicio directo M8)

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Planilla Ágil "Modo Excel"** | `/intranet/calificaciones`<br>*(Planilla Principal a 60 FPS)* | **CU-NOT-01** Parametrización de Rúbricas | **RF-36** Configuración de Criterios y Rúbricas |
| | | **CU-NOT-02** Ingreso y Publicación de Notas | **RF-37** Calificación en Vivo por Asignatura |
| | | **CU-NOT-03** Planilla en Modo Matriz Rápida | **RF-38** Navegación Matricial Ágil por Teclado |
| | | **CU-NOT-06** Cálculo Automatizado de Promedios | **RF-41** Motor de Promedios Parciales y Finales |
| | | **CU-NOT-07** Cierre Oficial y Bloqueo de Periodo | **RF-42** Cierre de Bimestre con Bloqueo de Edición |
| | | **CU-NOT-08** Rectificación Extraordinaria de Notas | **RF-43** Flujo Supervisado de Modificación |
| | | **CU-NOT-10** Llenado Asistido y Auto-Guardado | **RF-45** Auto-Guardado Batch con Debounce 400ms |
| | | **CU-NOT-11** Conversión Vigesimal a Literal CNEB | **RF-46** Motor de Equivalencia Oficial Dual |
| **Banco de Conclusiones MINEDU** | `/intranet/calificaciones`<br>*(Modal Asistente de Conclusiones)*| **CU-NOT-04** Asistente de Conclusiones Descriptivas | **RF-39** Sugerencia de Conclusiones según Logro |
| | | **CU-NOT-05** Colaboración Supervisada de Practicante| **RF-40** Asistencia de Practicantes en Borrador |
| **Portal de Evaluación y Familias**| `/intranet/calificaciones`<br>*(Pestaña "Actividades y Familias")* | **CU-NOT-09** Consulta de Notas para Estudiantes | **RF-44** Vista Transparente del Estudiante |
| | | **CU-NOT-12** Programación de Tareas y Exámenes | **RF-79** Calendario de Entregas y Evaluaciones |
| | | **CU-NOT-13** Carga Masiva desde Plantilla Excel | **RF-80** Importación de Calificaciones por Archivo |
| | | **CU-NOT-14** Control de Plazos y Alertas Docentes | **RF-81** Semáforo de Plazos de Cierre de Notas |
| | | **CU-NOT-15** Consulta de Notas por el Apoderado | **RF-82** Visualización de Calificaciones Familiares |

---

### Squad 4 — Analítica y Dashboards

#### Módulo M9: Mapas de Calor y Visualización Geo-Académica
* **Sección de Datos:** Vistas materializadas `vm_rendimiento_seccion`, `vm_asistencia_mensual`.
* **Módulo Backend:** `backend/src/modules/analytics/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Mapas Térmicos Pedagógicos** | `/intranet/analitica`<br>*(Pestaña "Mapa de Calor")* | **CU-MAP-01** Mapa de Calor de Rendimiento Escolar | **RF-47** Matriz de Color por Rendimiento de Aula |
| | | **CU-MAP-02** Mapa de Calor de Asistencia y Tardanzas| **RF-48** Matriz Térmica de Asistencia Escolar |
| | | **CU-MAP-03** Zoom y Navegación "Drill-Down" | **RF-49** Desglose desde Plantel hasta el Alumno |
| | | **CU-MAP-04** Análisis Gráfico Comparativo | **RF-50** Comparativa entre Secciones y Turnos |
| | | **CU-MAP-05** Semáforo de Asignaturas en Riesgo | **RF-51** Detección Temprana de Cursos Críticos |

---

#### Módulo M10: Dashboards Ejecutivos, Ficha 360° y Citas
* **Sección de Datos:** Vistas agregadas `vm_*`, `metricas_impacto_ssu`, `citas_apoderados`.
* **Módulo Backend:** `backend/src/modules/analytics/` y `backend/src/modules/ssu_impact/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Tableros de Control Directivo** | `/intranet/analitica`<br>*(Pestaña "Métricas / Deserción")* | **CU-DSH-01** Tablero Ejecutivo para Dirección | **RF-52** KPIs Institucionales y Asistencia General |
| | | **CU-DSH-02** Tablero Curricular para Coordinación | **RF-53** Avance Programático por Áreas |
| | | **CU-DSH-03** Resumen Diario para el Docente | **RF-54** Vista Rápida de Clases y Pendientes |
| | | **CU-DSH-04** Alertas de Deserción y Repitencia | **RF-55** Algoritmo de Detección de Deserción |
| | | **CU-DSH-07** Reportes de Diagnóstico Pedagógico | **RF-58** Diagnóstico para Consejos de Grado |
| | | **CU-DSH-08** Cumplimiento de Plazos de Calificación | **RF-83** Auditoría de Puntualidad en Llenado |
| **Ficha Radiográfica 360°** | `/intranet/analitica`<br>*(Modal "Ficha 360°")* | **CU-DSH-05** Radiografía Escolar 360° con Radar Chart| **RF-56** Perfil Pentagonal Integral del Alumno |
| **Métricas SSU y Citas** | `/intranet/analitica`<br>*(Pestaña "Impacto SSU / Citas")* | **CU-DSH-06** Tablero de Impacto del SSU IS-480 | **RF-57** Acreditación de Horas y Metas de Servicio |
| | | **CU-DSH-09** Agenda de Citas Docente - Apoderado | **RF-89** Programación y Reserva de Tutoría |

---

### Squad 5 — Secretaría y Portal Web

#### Módulo M11: Secretaría Digital, Certificados y SIAGIE
* **Sección de Datos:** `documentos_emitidos`, `cuadros_merito`, `expedientes_mesa_partes`, `solicitudes_certificado`, `exportaciones_siagie`.
* **Módulo Backend:** `backend/src/modules/document_crypto/` y `backend/src/modules/secretaria/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Emisión y Libretas Oficiales** | `/intranet/libretas`<br>*(Panel de Emisión Oficial)* | **CU-REP-01** Boletas de Información Escolar en PDF | **RF-59** Boletas Oficiales en PDF Vectorial |
| | | **CU-REP-02** Firma Hash SHA-256 y Código QR | **RF-60** Sellado Criptográfico Inmutable |
| | | **CU-REP-03** Cuadro de Mérito y Puestos de Honor | **RF-61** Cuadro de Mérito Escolar Anual |
| | | **CU-REP-04** Registro Auxiliar Oficial y Actas | **RF-62** Actas Finales Oficiales |
| | | **CU-REP-05** Reportes Consolidados de Asistencia | **RF-63** Récord Multiactor de Asistencias |
| | | **CU-REP-06** Exportación Abierta PDF y Excel SIAGIE | **RF-64** Exportaciones Estándar Homologadas |
| **Mesa de Partes y Certificados** | `/intranet/libretas`<br>*(Pestaña "Trámites / SIAGIE")* | **CU-TRA-01** Mesa de Partes Virtual y Expedientes | **RF-86** Mesa de Partes, Consultas y Reclamos |
| | | **CU-TRA-02** Solicitud y Emisión de Certificados | **RF-87** Certificados y Constancias en Línea |
| | | **CU-REP-07** Carga Homologada al SIAGIE | **RF-88** Generación de Archivos Planos SIAGIE |

---

#### Módulo M13: Portal Web Institucional y Difusión Pública
* **Sección de Datos:** `noticias`, `noticias_galeria`, `comunicados_cartelera`, `integraciones_redes`.
* **Módulo Backend:** Páginas públicas estáticas en Next.js (`app/(landing)/`) y `backend/src/modules/portal/`

| Submódulo (Pantalla) | Ruta Frontend / Vista | Caso de Uso (CU) | Requisito Funcional (RF) |
|---|---|---|---|
| **Verificador Criptográfico QR** | `/verificar/[token]`<br>*(Acceso Público sin Login)* | **CU-REP-02** Validación Pública Criptográfica de QR | **RF-60** Verificación en 1 Clic con Hash SHA-256 |
| **Portal Web Institucional** | `/`<br>`/niveles`<br>`/admision`<br>`/servicios` | **CU-PUB-03** Portal Web Responsivo y Accesible | **RF-71** Difusión Institucional y Convivencia Escolar |
| **Cartelera y Calendario Cívico** | `/`<br>*(Sección Comunicados)*<br>`/contacto` | **CU-PUB-01** Cartelera Digital de Comunicados | **RF-69** Publicación de Avisos a la Comunidad |
| | | **CU-PUB-02** Calendario Cívico y Escolar Interactivo | **RF-70** Fechas Cívicas y Actividades Escolares |
| **Gestión de Medios y Noticias** | `/noticias`<br>`/testimonios` | **CU-PUB-04** Gestor de Noticias y Galería de Fotos | **RF-84** Noticias con Galería y Programación |
| | | **CU-PUB-05** Integración con Facebook Oficial | **RF-85** Sincronización con Redes Sociales |

---

## III. Diseño y Sistema de Componentes (UI/UX)

### 1. Frontend Público: Regla y Suite `landing-design-guardian` (`/landing-aplicar`)

Definida oficialmente en el repositorio dentro de la suite **Landing Design Guardian**:

- **Ubicación de la Skill:** [`.agents/skills/landing-design-guardian/SKILL.md`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/.agents/skills/landing-design-guardian/SKILL.md)
- **Scripts de soporte:**
  - [`.agents/skills/landing-design-guardian/scripts/capture-landing.mjs`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/.agents/skills/landing-design-guardian/scripts/capture-landing.mjs)
  - [`.agents/skills/landing-design-guardian/scripts/guard-changes.mjs`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/.agents/skills/landing-design-guardian/scripts/guard-changes.mjs)
- **Regla complementaria:** [`.agents/rules/regla_despeje_cabecera.md`](../../00-gobernanza-y-alcance/reglas-ingenieria/regla-despeje-cabecera.md)
- **Comandos disponibles en la suite:**
  - `/landing-recopilar`: Extrae estilos *computed* reales del navegador.
  - `/landing-auditar`: Detecta brechas de espaciado, colores y tipografía.
  - **`/landing-aplicar`**: Aplica los tokens y componentes del landing de forma controlada con un snapshot previo de seguridad.
  - `/landing-verificar`: Comprueba que las 9 páginas públicas no tengan regresiones visuales.
  - `/landing-uniformizar`: Orquesta el flujo completo de inicio a fin.

---

### 2. Intranet / Sistema Interno: Regla de Diseño con [shadcn/ui](https://ui.shadcn.com/) y Paleta Institucional

- **Regla técnica oficial:** [`.agents/rules/regla_diseno_shadcn_ui.md`](../../00-gobernanza-y-alcance/reglas-ingenieria/regla-diseno-shadcn-ui.md)

#### Principios Clave de la Regla

1. **Estándar Exclusivo shadcn/ui:**
   - Todas las vistas de la intranet, dashboards y módulos de los squads deben construirse con componentes de [shadcn/ui](https://ui.shadcn.com/) sobre primitivas de **Radix UI** y **Tailwind CSS**.
   - Componentes auditables en código fuente dentro de `frontend/components/ui/` (`Card`, `Dialog`, `DropdownMenu`, `Tabs`, `Table`, `Badge`, `Button`, `Input`, etc.), combinando clases con `cn()` (`clsx` + `tailwind-merge` de [`frontend/lib/utils.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/lib/utils.ts)).
   - Quedan prohibidos los estilos inline o `div` genéricos cuando exista un componente canónico de `shadcn/ui`.

2. **Mapeo Oficial de la Paleta Institucional:**
   Los tokens semánticos de `shadcn/ui` se enlazan directamente a las variables CSS de [`frontend/app/globals.css`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/globals.css):

   | Token `shadcn/ui` | Variable CSS del Proyecto | Color Hex | Uso en Pantalla |
   | :--- | :--- | :---: | :--- |
   | `--primary` | `--primary-colors-primary-brand` | `#4F000B` | **Borgoña Institucional:** Botones de acción principal, headers activos y acentos clave. |
   | `--primary-foreground` | `--primary-colors-secondary-brand` | `#FFFFFF` | Texto de alto contraste sobre superficies borgoña. |
   | `--secondary` | `--accent-colors-ivory` | `#FAF7F3` | Superficies suaves de tarjetas secundarias y paneles. |
   | `--accent` | `--accent-colors-gold` | `#AF8846` | **Dorado Académico:** Cuadro de honor, conclusiones AD/A y badges destacados. |
   | `--muted` | `--secondary-colors-gray-100` | `#F6F6F6` | Fondos neutrales e inputs deshabilitados. |
   | `--muted-foreground` | `--secondary-colors-gray-600` | `#626262` | Textos secundarios, fechas y leyendas. |
   | `--destructive` | `--utilities-error` | `#D04343` | Bajas lógicas, alertas de deserción escolar y advertencias. |
   | `--border` / `--input` | `--secondary-colors-gray-200` | `#EAEAEA` | Bordes sutiles de `1px` en tarjetas e inputs. |
   | `--ring` | `--secondary-colors-primary-brand-light` | `#8F1025` | Anillo de foco accesible para accesibilidad (WCAG 2.1 AA). |

3. **Frontera Clara de Diseño:**
   - **Zona Pública (`app/(landing)/`):** Rige **Landing Design Guardian** (`/landing-aplicar`). Mantiene intacta la identidad visual institucional de marketing.
   - **Zona Privada (`app/(intranet)/`):** Rige **shadcn/ui**. Interfaces productivas, limpias, técnicas y accesibles con Radix UI.

---

## IV. Rutas Propuestas para la Implementación Total

Para implementar una arquitectura de rutas **estable, escalable, desacoplada y mantenible** en Next.js 15 (App Router), la división se basa en tres dimensiones clave:

1. **Nivel de Exposición y Seguridad:** Rutas Públicas (sin credenciales), Rutas de Autenticación/Autoservicio (token temporal/un uso) y Rutas Privadas de Intranet (con sesión JWT activa y autorización RBAC).
2. **Contexto de Visualización (Layouts):** Separación visual entre el Portal Institucional, las pantallas completas (como el Kiosco de Portería) y el Entorno de Trabajo de Intranet (`Sidebar` + `Header` + `SessionGate`).
3. **Semántica de Negocio:** Rutas descriptivas y modulares alineadas a los 13 módulos del sistema y a los roles de usuario.

### 1. Clasificación Conceptual: Rutas Públicas vs. Rutas Privadas

```text
                             SISTEMA DE RUTAS
                                    │
       ┌────────────────────────────┴────────────────────────────┐
       ▼                                                         ▼
 RUTAS PÚBLICAS                                           RUTAS PRIVADAS (INTRANET)
 (Sin autenticación previa)                               (SessionGate + JWT + RBAC)
  ├── 1. Portal Web Institucional                          ├── Hub Central (/intranet)
  ├── 2. Servicios de Trámites Abiertos                    ├── Módulos de Gestión por Rol
  ├── 3. Verificador Criptográfico QR                      └── Modo Kiosco Portería
  └── 4. Flujo de Acceso / Autoservicio                        (Standalone Offline-First)
```

| Tipo de Ruta | Autenticación Requerida | Layout / Entorno | Objetivos Principales |
| :--- | :--- | :--- | :--- |
| **Pública Institucional** | Ninguna (Acceso abierto a la comunidad y buscadores) | `(landing)` (Cabecera y pie institucionales con identidad borgoña/azul UNSCH) | Información institucional, matrícula, noticias, calendario cívico y contacto. |
| **Pública de Servicio** | Ninguna (Token en URL o captcha) | `(landing)` o minimalista | Verificación de autenticidad de libretas/certificados con QR y consulta de expedientes. |
| **Autoservicio de Acceso** | Token de uso único / temporal | `(auth)` (Tarjeta centrada con fondo institucional) | Login, recuperación de contraseña, activación de cuenta y validación de apoderado. |
| **Privada (Intranet)** | Obligatoria (Access Token en memoria + cookie `HttpOnly`) | `(intranet)` (Dashboard layout con sidebar, breadcrumbs y notificaciones) | Operación administrativa, académica, pedagógica y directiva según permisos RBAC. |
| **Privada de Alto Rendimiento (Kiosco)** | Sesión de terminal de portería + IndexedDB | Layout Kiosco (Pantalla completa sin distracciones, táctil, < 200 ms) | Marcación ultrarrápida por código QR óptico y funcionamiento offline-first. |

---

### 2. Mapa Detallado de Rutas Propuestas

#### A. Zona Pública y Servicios Abiertos (`app/(landing)/`)

| URL Propuesta | Módulo | Acceso | Finalidad |
| :--- | :---: | :---: | :--- |
| `/` | M13 | Público | Página de inicio del portal institucional. |
| `/niveles` | M13 | Público | Oferta educativa (Inicial, Primaria y Secundaria). |
| `/admision` | M13 | Público | Requisitos y cronograma del proceso de admisión. |
| `/servicios` | M13 | Público | Talleres, biblioteca, laboratorios y pastoral. |
| `/noticias` | M13 | Público | Gestor de comunicados, eventos y galería fotográfica. |
| `/noticias/[slug]` | M13 | Público | Detalle de noticia o comunicado oficial. |
| `/por-que-elegirnos` | M13 | Público | Identidad, proyecto pedagógico y valores UNSCH. |
| `/contacto` | M13 | Público | Canales oficiales, ubicación y formulario de contacto. |
| `/verificar/[token]` | M11 | Público | **Verificador Criptográfico:** Valida firma SHA-256 de libretas/certificados leídos con QR. |
| `/tramites/consulta` | M11 | Público | Consulta ciudadana del estado de expedientes de Mesa de Partes. |

#### B. Zona de Acceso y Autoservicio (`app/(auth)/` o `app/(intranet)/...`)

| URL Propuesta | Módulo | Mecanismo de Seguridad | Finalidad |
| :--- | :---: | :--- | :--- |
| `/login` | M1 | Petición pública hacia `/api/v1/auth/login` | Inicio de sesión unificado multirrol. |
| `/recuperar-clave` | M1 | Envío de enlace temporal de 1 uso por SMTP | Solicitud de restablecimiento de contraseña. |
| `/restablecer-clave` | M1 | Token criptográfico temporal en query param | Ingreso de nueva contraseña segura. |
| `/activar-cuenta` | M1/M2 | Enlace de activación emitido por el administrador | Primera configuración de clave para personal nuevo. |
| `/activar-apoderado` | M2 | Token de invitación + verificación de parentesco | Registro del apoderado con consentimiento Ley 29733. |

#### C. Zona Privada (Intranet Institucional `app/(intranet)/intranet/`)

Organizada en submódulos semánticos según squad y responsabilidad funcional:

##### 1. Núcleo, Seguridad y Configuración (Squad 1: M1, M2, M3, M12)

| URL Propuesta | Módulo | Roles Autorizados | Finalidad |
| :--- | :---: | :--- | :--- |
| `/intranet` | Hub | Todos los autenticados | Tablero principal con accesos rápidos según el rol. |
| `/intranet/perfil` | M2 | Todos los autenticados | Datos personales y cambio autónomo de contraseña. |
| `/intranet/notificaciones` | M2 | Todos los autenticados | Centro de avisos internos y confirmaciones por email. |
| `/intranet/administracion/usuarios` | M2 | Superadmin, Director | Directorio de personal, altas, bajas e importación masiva. |
| `/intranet/administracion/roles` | M1 | Superadmin | Gestión de roles, privilegios y matriz RBAC. |
| `/intranet/administracion/apoderados` | M2 | Superadmin, Director, Secretaría | Padrón de apoderados y gestión de consentimientos. |
| `/intranet/configuracion/anio-escolar` | M3 | Superadmin, Director | Calendario, periodos académicos, grados, secciones y aforos. |
| `/intranet/configuracion/escalas` | M3 | Superadmin, Coordinador Académico | Definición de escalas de calificación (Vigesimal y CNEB). |
| `/intranet/auditoria` | M12 | Superadmin, Auditor | Bitácora inmutable con cadena hash y Ley 29733. |

##### 2. Gestión Académica, Matrícula y Asistencia (Squad 2: M4, M5, M6, M7)

| URL Propuesta | Módulo | Roles Autorizados | Finalidad |
| :--- | :---: | :--- | :--- |
| `/intranet/matricula` | M4 | Secretaría, Director | Padrón estudiantil, asignación de secciones e importación SIAGIE. |
| `/intranet/matricula/nominas` | M4 | Secretaría, Coordinador | Consulta y emisión de nóminas oficiales de matrícula. |
| `/intranet/asistencia/aula` | M5 | Docentes, Practicantes, Tutores | Toma diaria ordinaria de asistencia en aula (con WebSockets). |
| `/intranet/asistencia/justificaciones` | M5 | Secretaría, Auxiliares, Docentes | Registro formal y validación de inasistencias y tardanzas. |
| `/intranet/asistencia/carnes` | M5 | Secretaría, Auxiliares | Emisión e impresión masiva de carnés con código QR. |
| `/intranet/asistencia/kiosco` | M5 | Personal de Portería ('Wachiman') | Kiosco de portería Offline-First táctil (< 200 ms). |
| `/intranet/practicantes/horas` | M6 | Practicantes EPIS-UNSCH, Docente Asesor | Registro diario de jornada y cómputo de horas SSU IS-480. |
| `/intranet/practicantes/fichas` | M6 | Docente Guía, Coordinador SSU | Aprobación periódica y emisión de fichas para la universidad. |
| `/intranet/docentes/jornada` | M7 | Docentes Contratados, Dirección | Marcación de horas dictadas, justificaciones y reprogramación. |

##### 3. Calificaciones y Modo Excel (Squad 3: M8)

| URL Propuesta | Módulo | Roles Autorizados | Finalidad |
| :--- | :---: | :--- | :--- |
| `/intranet/calificaciones/planilla` | M8 | Docentes, Practicantes supervisados | Planilla interactiva "Modo Excel" (60 FPS, Debounce 400ms). |
| `/intranet/calificaciones/conclusiones` | M8 | Docentes | Asistente y banco de conclusiones sugeridas por logro MINEDU. |
| `/intranet/calificaciones/actividades` | M8 | Docentes | Calendario y programación de tareas, prácticas y exámenes. |
| `/intranet/calificaciones/rectificaciones` | M8 | Director, Docente | Solicitud y aprobación de rectificaciones de periodos cerrados. |
| `/intranet/mis-calificaciones` | M8 | Estudiantes, Apoderados | Consulta individual de calificaciones bimestrales y conclusiones. |

##### 4. Analítica, Mapas de Calor y Dashboards (Squad 4: M9, M10)

| URL Propuesta | Módulo | Roles Autorizados | Finalidad |
| :--- | :---: | :--- | :--- |
| `/intranet/analitica/tablero-directivo` | M10 | Director, Subdirectores | KPIs institucionales, asistencia general y rendimiento global. |
| `/intranet/analitica/mapas-calor` | M9 | Dirección, Coordinación, Docentes | Mapas térmicos de notas y asistencia con zoom *Drill-Down*. |
| `/intranet/analitica/desercion` | M10 | Dirección, Tutoría, Psicología | Alertas preventivas de deserción, repitencia y ausentismo crónico. |
| `/intranet/analitica/estudiante/[id]/360` | M10 | Dirección, Docentes, Tutores | Radiografía Escolar 360° con gráfico de radar pentagonal. |
| `/intranet/analitica/impacto-ssu` | M10 | Coordinación SSU, Docentes Guía | Métricas de impacto y acreditación del servicio IS-480. |
| `/intranet/citas` | M10 | Docentes, Tutores, Apoderados | Agenda de citas y entrevistas de atención a padres de familia. |

##### 5. Secretaría Digital, Libretas y Certificación (Squad 5: M11)

| URL Propuesta | Módulo | Roles Autorizados | Finalidad |
| :--- | :---: | :--- | :--- |
| `/intranet/secretaria/libretas` | M11 | Secretaría, Dirección | Emisión masiva de boletas de información con hash SHA-256. |
| `/intranet/secretaria/actas` | M11 | Secretaría, Dirección | Emisión y descarga de registros auxiliares y actas consolidadas. |
| `/intranet/secretaria/cuadro-merito` | M11 | Dirección, Secretaría | Cuadro de honor y puestos de mérito por grado y nivel. |
| `/intranet/secretaria/certificados` | M11 | Secretaría | Emisión en línea de constancias de estudio y certificados. |
| `/intranet/secretaria/siagie` | M11 | Secretaría | Generación y control de archivos homologados para el SIAGIE. |
| `/intranet/secretaria/mesa-partes` | M11 | Secretaría, Mesa de Partes | Atención de expedientes, solicitudes, reclamos y trámites. |

---

### 3. Propuesta de Estructura Física de Archivos en Next.js (App Router)

Para implementar esta arquitectura sin romper compatibilidad con el código actual, se propone la siguiente organización limpia en `frontend/app/`:

```text
frontend/app/
│
├── layout.tsx                              # Proveedor raíz: PrimeProvider, fuentes y globals.css
├── globals.css                             # Variables CSS (Verde botella, Azul UNSCH, Dorado)
│
├── (landing)/                              # GRUPO PÚBLICO (Sin autenticación previa)
│   ├── layout.tsx                          # Layout con Navbar pública y Footer institucional
│   ├── page.tsx                            # Inicio (Home)
│   ├── admision/page.tsx
│   ├── niveles/page.tsx
│   ├── noticias/
│   │   ├── page.tsx                        # Listado de noticias
│   │   └── [slug]/page.tsx                 # Detalle de noticia
│   ├── servicios/page.tsx
│   ├── por-que-elegirnos/page.tsx
│   ├── contacto/page.tsx
│   ├── verificar/
│   │   └── [token]/page.tsx                # Verificador público criptográfico QR (RF-60)
│   └── tramites/
│       └── consulta/page.tsx               # Consulta pública de estado de trámite (RF-86)
│
├── (auth)/                                 # GRUPO AUTOSERVICIO / AUTENTICACIÓN
│   ├── layout.tsx                          # Layout centrado sin sidebar
│   ├── login/page.tsx
│   ├── recuperar-clave/page.tsx
│   ├── restablecer-clave/page.tsx
│   ├── activar-cuenta/page.tsx
│   └── activar-apoderado/page.tsx
│
├── (intranet)/                             # GRUPO INTRANET (SessionGate + RBAC)
│   ├── layout.tsx                          # SessionProvider + SessionGate + DashboardShell
│   └── intranet/
│       ├── page.tsx                        # Hub principal
│       ├── perfil/page.tsx                 # Perfil de usuario
│       ├── notificaciones/page.tsx         # Centro de notificaciones
│       │
│       ├── administracion/                 # Squad 1: Core & Admin
│       │   ├── usuarios/page.tsx
│       │   ├── roles/page.tsx
│       │   ├── apoderados/page.tsx
│       │   └── auditoria/page.tsx
│       │
│       ├── configuracion/                  # Squad 1: Escuela & Calendario
│       │   ├── anio-escolar/page.tsx
│       │   └── escalas/page.tsx
│       │
│       ├── matricula/                      # Squad 2: Alumnos & Matrícula
│       │   ├── page.tsx
│       │   └── nominas/page.tsx
│       │
│       ├── asistencia/                     # Squad 2: Asistencia & Kiosco
│       │   ├── aula/page.tsx
│       │   ├── carnes/page.tsx
│       │   └── justificaciones/page.tsx
│       │
│       ├── practicantes/                   # Squad 2: SSU IS-480
│       │   ├── horas/page.tsx
│       │   └── fichas/page.tsx
│       │
│       ├── docentes/                       # Squad 2: Jornada Docente
│       │   └── jornada/page.tsx
│       │
│       ├── calificaciones/                 # Squad 3: Calificaciones
│       │   ├── planilla/page.tsx           # Modo Excel 60 FPS
│       │   ├── conclusiones/page.tsx       # Banco MINEDU
│       │   ├── actividades/page.tsx
│       │   └── rectificaciones/page.tsx
│       │
│       ├── analitica/                      # Squad 4: Analítica & Dashboards
│       │   ├── tablero-directivo/page.tsx
│       │   ├── mapas-calor/page.tsx
│       │   ├── desercion/page.tsx
│       │   ├── estudiante/[id]/360/page.tsx
│       │   └── impacto-ssu/page.tsx
│       │
│       ├── citas/page.tsx                  # Squad 4: Agenda Familias
│       │
│       └── secretaria/                     # Squad 5: Libretas, Certificados & SIAGIE
│           ├── libretas/page.tsx
│           ├── actas/page.tsx
│           ├── cuadro-merito/page.tsx
│           ├── certificados/page.tsx
│           ├── siagie/page.tsx
│           └── mesa-partes/page.tsx
│
└── kiosco/                                 # VISTA DEDICADA KIOSCO (Squad 2)
    └── page.tsx                            # Pantalla completa táctil Offline-First (<200ms)
```

---

### 4. Estrategia de Migración y Compatibilidad Inmediata

Para que este nuevo esquema coexista con las rutas actuales (`/intranet/usuarios`, `/intranet/asistencia`, `/intranet/calificaciones`, `/intranet/analitica`, `/intranet/libretas`) sin romper enlaces existentes:

1. **Rutas Alias / Redirecciones transparentes:**
   En `frontend/next.config.js` o mediante redirección `307`:
   - `/intranet/usuarios` → `/intranet/administracion/usuarios`
   - `/intranet/asistencia` → `/intranet/asistencia/aula`
   - `/intranet/calificaciones` → `/intranet/calificaciones/planilla`
   - `/intranet/analitica` → `/intranet/analitica/tablero-directivo`
   - `/intranet/libretas` → `/intranet/secretaria/libretas`

2. **Páginas Delgadas (Thin Pages):**
   Cumpliendo estrictamente la directiva de arquitectura ([`docs/architecture/03-frontend.md`](../../03-arquitectura-y-diseno/arquitectura-aplicada/03-frontend.md)), cada `page.tsx` contendrá únicamente sus `metadata` e invocará la vista modular correspondiente del squad (`CoreModuleView`, `AsistenciaModuleView`, `CalificacionesModuleView`, etc.), garantizando cero duplicación de lógica y compilación inmediata.

---

## V. Pantallas Propuestas a Base de las Rutas

El desfase entre el número de archivos y el volumen de rutas se debe a la arquitectura actual de la intranet: **en el código existen físicamente 20 páginas (`page.tsx`), pero dentro de las páginas de intranet se albergan múltiples vistas funcionales mediante pestañas (`TabView`) y ventanas modales.**

A continuación se reformula y aclara el conteo con precisión matemática y su correspondencia exacta.

### 1. Resumen Ejecutivo de Pantallas

```text
                               PANTALLAS DEL SISTEMA
                                        │
           ┌────────────────────────────┼────────────────────────────┐
           ▼                            ▼                            ▼
  9 PÁGINAS PÚBLICAS           5 PÁGINAS DE ACCESO          6 PÁGINAS DE INTRANET
  (Portal Institucional)     (Autoservicio / Auth)      (Albergan 22 vistas con Tabs)
           │                            │                            │
           └────────────────────────────┼────────────────────────────┘
                                        │
                                        ▼
                   TOTAL: 20 Rutas físicas (`page.tsx`)
               = 36 Pantallas/Vistas Operativas de Usuario
```

- **Nivel Físico (Rutas URL actuales en Next.js):** **20 páginas** (`page.tsx`).
- **Nivel Operativo (Vistas de trabajo con Tabs y Modales):** **36 pantallas operativas**.
- **Nivel Propuesto (Desacoplar cada pestaña en su propia URL):** **36 rutas directas y navegables**.

---

### 2. Tabla Consolidada: Ruta Actual vs. Vista Operativa vs. Ruta Propuesta

#### A. Zona Pública: Portal Institucional y Servicios (9 Pantallas Físicas = 9 Rutas)

En esta zona, cada pantalla física ya es una ruta URL independiente:

| N.° | Pantalla / Vista | Ruta Física Actual (`page.tsx`) | Ruta Propuesta | Casos de Uso (CU) | Requisitos Funcionales (RF) |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **1** | Inicio / Home Institucional | `/` | `/` | CU-PUB-03 | RF-71 |
| **2** | Niveles Educativos | `/niveles` | `/niveles` | CU-PUB-03 | RF-71 |
| **3** | Admisión y Matrícula | `/admision` | `/admision` | CU-PUB-03 | RF-71 |
| **4** | Servicios y Talleres | `/servicios` | `/servicios` | CU-PUB-03 | RF-71 |
| **5** | Noticias y Comunicados | `/noticias` | `/noticias` | CU-PUB-04 | RF-84 |
| **6** | Identidad y Valores | `/por-que-elegirnos` | `/por-que-elegirnos` | CU-PUB-03 | RF-71 |
| **7** | Contacto y Ubicación | `/contacto` | `/contacto` | CU-PUB-01, CU-PUB-02 | RF-69, RF-70 |
| **8** | Testimonios de la Comunidad | `/testimonios` | `/testimonios` | CU-PUB-04 | RF-84 |
| **9** | **Verificador Criptográfico QR** | `/verificar/[token]` | `/verificar/[token]` | **CU-REP-02** | **RF-60** |

#### B. Zona de Acceso y Autoservicio (5 Pantallas Físicas = 5 Rutas)

Pantallas de autenticación y flujos de un solo uso por token seguro:

| N.° | Pantalla / Vista | Ruta Física Actual (`page.tsx`) | Ruta Propuesta | Casos de Uso (CU) | Requisitos Funcionales (RF) |
| :---: | :--- | :--- | :--- | :---: | :---: |
| **10** | Login Unificado Multirrol | `/login` | `/login` | CU-SEG-01, CU-SEG-02 | RF-01, RF-02 |
| **11** | Recuperación de Contraseña | `/recuperar-clave` | `/recuperar-clave` | CU-SEG-03 | RF-03 |
| **12** | Restablecimiento de Contraseña | `/restablecer-clave` | `/restablecer-clave` | CU-SEG-03 | RF-03 |
| **13** | Activación de Cuenta de Personal | `/activar-cuenta` | `/activar-cuenta` | CU-USR-01 | RF-05 |
| **14** | Activación y Vínculo de Apoderado | `/activar-apoderado` | `/activar-apoderado` | CU-USR-08 | RF-75 |

#### C. Zona Privada: Intranet Institucional (6 Páginas Físicas que albergan 22 Vistas Operativas)

Aquí radica la diferencia: hoy 6 páginas contienen 22 vistas funcionales agrupadas en pestañas (`TabView`) y modales.

##### Hub Principal (1 Pantalla)

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Tab | Ruta Propuesta | CUs y RFs |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **15** | Tablero Central de Bienvenida | `/intranet` | `IntranetHubView` | `/intranet` | Acceso unificado al sistema |

##### Squad 1: Core, Usuarios y Configuración (1 Página Física → 8 Vistas Operativas)

Archivo actual: `frontend/app/(intranet)/intranet/usuarios/page.tsx` con `CoreModuleView.tsx`:

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Tab | Ruta Propuesta (URL Propia) | Casos de Uso | Requisitos Funcionales |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **16** | Directorio y Altas de Personal | `/intranet/usuarios` | Pestaña `"Usuarios"` | `/intranet/administracion/usuarios` | CU-USR-01, 02, 04, 06 | RF-05, RF-06, RF-08, RF-72 |
| **17** | Calendario y Años Lectivos | `/intranet/usuarios` | Pestaña `"Año lectivo"` | `/intranet/configuracion/anio-escolar` | CU-INS-01, 02, 03, 05 | RF-10, RF-11, RF-12, RF-14 |
| **18** | Escalas Duales CNEB | `/intranet/usuarios` | Tab `"Año lectivo"` (Sub-escala) | `/intranet/configuracion/escalas` | CU-INS-04 | RF-13 |
| **19** | Avisos y Notificaciones | `/intranet/usuarios` | Pestaña `"Avisos"` | `/intranet/notificaciones` | CU-USR-09 | RF-76 |
| **20** | Auditoría Criptográfica Hash | `/intranet/usuarios` | Pestaña `"Auditoría"` | `/intranet/auditoria` | CU-AUD-01, 02, 03, 04 | RF-65, RF-66, RF-67, RF-68 |
| **21** | Roles y Matriz RBAC | `/intranet/usuarios` | Pestaña `"Roles"` | `/intranet/administracion/roles` | CU-SEG-04, CU-USR-07 | RF-04, RF-73 |
| **22** | Padrón de Apoderados | `/intranet/usuarios` | Pestaña `"Apoderados"` | `/intranet/administracion/apoderados` | CU-USR-08 | RF-75 |
| **23** | Mi Perfil y Contraseña | `/intranet/usuarios` | Pestaña `"Mi perfil"` | `/intranet/perfil` | CU-USR-05 | RF-09 |

##### Squad 2: Matrícula y Asistencia (1 Página Física → 5 Vistas Operativas)

Archivo actual: `frontend/app/(intranet)/intranet/asistencia/page.tsx` con `AsistenciaModuleView.tsx`:

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Tab | Ruta Propuesta (URL Propia) | Casos de Uso | Requisitos Funcionales |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **24** | Matrícula y Padrón Escolar | `/intranet/asistencia` | Panel `"Matrícula"` | `/intranet/matricula` | CU-ACD-01, 02, 03, 05, 06 | RF-15, RF-16, RF-17, RF-19, RF-78 |
| **25** | Asistencia de Aula y Alertas | `/intranet/asistencia` | Panel `"Asistencia Aula"` | `/intranet/asistencia/aula` | CU-AST-01, 03, 04, 05, 08, 09 | RF-20, RF-22, RF-23, RF-24, RF-27, RF-77 |
| **26** | Kiosco Portería y Carnés QR | `/intranet/asistencia` | Panel `"Kiosco de Portería"` | `/intranet/asistencia/kiosco`<br>*(o `/kiosco` standalone)* | CU-AST-02, 06, 07 | RF-21, RF-25, RF-26 |
| **27** | Practicantes SSU IS-480 | `/intranet/asistencia` | Panel `"Practicantes SSU"` | `/intranet/practicantes/horas` | CU-PRA-01, 02, 03, 04, 05 | RF-28, RF-29, RF-30, RF-31, RF-74 |
| **28** | Jornada Docentes Contratados | `/intranet/asistencia` | Panel `"Jornada Docente"` | `/intranet/docentes/jornada` | CU-DOC-01, 02, 03, 04, CU-ACD-04 | RF-32, RF-33, RF-34, RF-35, RF-18 |

##### Squad 3: Calificaciones y Modo Excel (1 Página Física → 3 Vistas Operativas)

Archivo actual: `frontend/app/(intranet)/intranet/calificaciones/page.tsx` con `CalificacionesModuleView.tsx`:

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Modal | Ruta Propuesta (URL Propia) | Casos de Uso | Requisitos Funcionales |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **29** | Planilla Ágil "Modo Excel" | `/intranet/calificaciones` | Tabla a 60 FPS con Debounce | `/intranet/calificaciones/planilla` | CU-NOT-01, 02, 03, 06, 07, 08, 10, 11 | RF-36, 37, 38, 41, 42, 43, 45, 46 |
| **30** | Asistente Conclusiones MINEDU | `/intranet/calificaciones` | Modal Banco de Conclusiones | `/intranet/calificaciones/conclusiones` | CU-NOT-04, CU-NOT-05 | RF-39, RF-40 |
| **31** | Evaluaciones, Tareas y Familias | `/intranet/calificaciones` | Panel Calendario / Importación | `/intranet/calificaciones/actividades` | CU-NOT-09, 12, 13, 14, 15 | RF-44, RF-79, RF-80, RF-81, RF-82 |

##### Squad 4: Analítica y Dashboards (1 Página Física → 4 Vistas Operativas)

Archivo actual: `frontend/app/(intranet)/intranet/analitica/page.tsx` con `AnaliticaModuleView.tsx`:

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Tab / Modal | Ruta Propuesta (URL Propia) | Casos de Uso | Requisitos Funcionales |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **32** | Mapas Térmicos con Drill-Down | `/intranet/analitica` | Pestaña `"calor"` | `/intranet/analitica/mapas-calor` | CU-MAP-01, 02, 03, 04, 05 | RF-47, RF-48, RF-49, RF-50, RF-51 |
| **33** | Tablero Ejecutivo y Deserción | `/intranet/analitica` | Pestaña `"desercion"` | `/intranet/analitica/tablero-directivo` | CU-DSH-01, 02, 03, 04, 07, 08 | RF-52, RF-53, RF-54, RF-55, RF-58, RF-83 |
| **34** | Ficha Escolar 360° (Radar) | `/intranet/analitica` | Modal `"Ficha 360°"` | `/intranet/analitica/estudiante/[id]/360` | CU-DSH-05 | RF-56 |
| **35** | Impacto SSU y Citas de Padres | `/intranet/analitica` | Pestaña `"merito"` (Métricas SSU) | `/intranet/analitica/impacto-ssu` y `/intranet/citas` | CU-DSH-06, CU-DSH-09 | RF-57, RF-89 |

##### Squad 5: Secretaría y Certificación (1 Página Física → 2 Vistas Operativas)

Archivo actual: `frontend/app/(intranet)/intranet/libretas/page.tsx` con `SecretariaModuleView.tsx`:

| N.° | Vista Operativa | Ruta Actual (`page.tsx`) | Componente / Tab | Ruta Propuesta (URL Propia) | Casos de Uso | Requisitos Funcionales |
| :---: | :--- | :--- | :--- | :--- | :---: | :---: |
| **36** | Emisión Oficial (Libretas, Actas y Mérito) | `/intranet/libretas` | Panel Principal con firma SHA-256 | `/intranet/secretaria/libretas` | CU-REP-01, 02, 03, 04, 05, 06 | RF-59, RF-60, RF-61, RF-62, RF-63, RF-64 |
| **37** | Trámites, Certificados y SIAGIE | `/intranet/libretas` | Panel Trámites / SIAGIE | `/intranet/secretaria/tramites` | CU-TRA-01, CU-TRA-02, CU-REP-07 | RF-86, RF-87, RF-88 |

---

### 3. Conclusión del Conteo

- **Actualmente en el código (`frontend/app/`):** **20 archivos `page.tsx`** (9 Landing pública + 5 Auth/Autoservicio + 6 Intranet concentrada).
- **Vistas de pantalla operativas reales:** **37 pantallas** (9 públicas + 5 auth + 1 hub + 22 vistas modulares con tabs/modales).
- **Si se desacopla a 1 URL por submódulo:** El sistema tendrá exactamente **37 rutas directas**, mejorando la indexabilidad de roles, el uso de marcadores del navegador y la división de código (*code splitting*).

---

## VI. Estado Actual Relacional (BD – Backend – Frontend)

A continuación se presenta la **Matriz Técnica de Implementación de las 37 Pantallas/Vistas Operativas del Sistema**, evaluando de forma independiente y exhaustiva cada capa: **Base de Datos (BD)**, **Backend (API)** y **Frontend (UI)**.

### 1. Leyenda de Estados

- **[OK] Implementado:** Código/Esquema completo, estructurado y funcional en el repositorio.
- **[PARCIAL] Parcial / Simulado:** Existe estructura base, pero falta migración específica, datos reales o integración completa de punta a punta.
- **[PENDIENTE] No Implementado:** Capa ausente o pendiente de diseño formal.
- **[E2E] Completo E2E:** Flujo integrado desde la UI hasta la Base de Datos.
- **[SSG] Estático / SSG:** Página web pública estática (sin requerimiento de API o con consumo de contenido local).

### 2. Matriz de Implementación por Pantalla (1 a 37)

#### A. Zona Pública: Portal Web Institucional y Verificación Criptográfica

| N.° | Pantalla / Vista | Ruta Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **1** | **Inicio / Home Institucional** | `/` | [PARCIAL] `comunicados_cartelera` | [PARCIAL] `GET /api/v1/portal/feed` | [OK] `app/(landing)/page.tsx` + `Home.tsx` | [E2E] Completo E2E |
| **2** | **Niveles Educativos** | `/niveles` | — *(No requiere)* | — *(No requiere)* | [OK] `app/(landing)/niveles/page.tsx` | [SSG] Estático / SSG |
| **3** | **Admisión y Matrícula** | `/admision` | [PARCIAL] `configuracion_institucional` | [PARCIAL] `GET /api/v1/school/institution` | [OK] `app/(landing)/admision/page.tsx` | [SSG] Estático / SSG |
| **4** | **Servicios y Talleres** | `/servicios` | — *(No requiere)* | — *(No requiere)* | [OK] `app/(landing)/servicios/page.tsx` | [SSG] Estático / SSG |
| **5** | **Noticias y Comunicados** | `/noticias` | [PARCIAL] `noticias`, `noticias_galeria` | [PARCIAL] `GET /api/v1/portal/news` | [OK] `app/(landing)/noticias/page.tsx` | [E2E] Completo E2E |
| **6** | **Por Qué Elegirnos (Identidad)**| `/por-que-elegirnos` | — *(No requiere)* | — *(No requiere)* | [OK] `app/(landing)/por-que-elegirnos/page.tsx` | [SSG] Estático / SSG |
| **7** | **Contacto y Ubicación** | `/contacto` | [PARCIAL] `dias_no_lectivos` | [PARCIAL] `GET /api/v1/public/calendar` | [OK] `app/(landing)/contacto/page.tsx` | [E2E] Completo E2E |
| **8** | **Testimonios de la Comunidad** | `/testimonios` | — *(No requiere)* | — *(No requiere)* | [OK] `app/(landing)/testimonios/page.tsx` | [SSG] Estático / SSG |
| **9** | **Verificador Criptográfico QR** | `/verificar/[token]` | [OK] `documentos_emitidos` | [OK] `GET /api/v1/public/verify/:token` | [OK] `app/(landing)/verificar/[token]/page.tsx` | [E2E] Completo E2E |

---

#### B. Zona de Acceso y Autoservicio de Cuentas

| N.° | Pantalla / Vista | Ruta Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **10** | **Login Unificado Multirrol** | `/login` | [OK] `usuarios`, `sesiones_usuario` | [OK] `POST /api/v1/auth/login`, `GET /me` | [OK] `app/(intranet)/login/page.tsx` | [E2E] Completo E2E |
| **11** | **Recuperación de Contraseña** | `/recuperar-clave` | [OK] `enlaces_acceso`, `envios_correo` | [OK] `POST /api/v1/auth/forgot-password` | [OK] `app/(intranet)/recuperar-clave/page.tsx` | [E2E] Completo E2E |
| **12** | **Restablecimiento de Clave** | `/restablecer-clave` | [OK] `enlaces_acceso`, `usuarios` | [OK] `POST /api/v1/auth/reset-password` | [OK] `app/(intranet)/restablecer-clave/page.tsx` | [E2E] Completo E2E |
| **13** | **Activación de Cuenta Personal**| `/activar-cuenta` | [OK] `personas`, `usuarios`, `enlaces`| [OK] `POST /api/v1/auth/activate` | [OK] `app/(intranet)/activar-cuenta/page.tsx` | [E2E] Completo E2E |
| **14** | **Activación de Apoderado** | `/activar-apoderado` | [OK] `fichas_apoderados_verificados` | [OK] `POST /api/v1/guardians/activate` | [OK] `app/(intranet)/activar-apoderado/page.tsx` | [E2E] Completo E2E |

---

#### C. Zona Privada (Intranet): Hub y Squad 1 (Core, Seguridad y Configuración)

| N.° | Pantalla / Vista (Submódulo) | Ruta Física Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **15** | **Hub / Dashboard Central** | `/intranet` | [OK] `usuarios`, `roles`, `instituciones` | [OK] `GET /api/v1/auth/me` | [OK] `app/(intranet)/intranet/page.tsx` | [E2E] Completo E2E |
| **16** | **Directorio y Altas de Personal**| `/intranet/usuarios`<br>*(Tab "Usuarios")* | [OK] `personas`, `usuarios` | [OK] `GET/POST /api/v1/users`, `/import` | [OK] `CoreModuleView.tsx` (`UsersPanel`) | [E2E] Completo E2E |
| **17** | **Calendario y Año Lectivo** | `/intranet/usuarios`<br>*(Tab "Año lectivo")* | [OK] `anios_lectivos`, `periodos` | [OK] `GET/POST /api/v1/school/years` | [OK] `CoreModuleView.tsx` (`SchoolPanel`) | [E2E] Completo E2E |
| **18** | **Escalas Duales CNEB** | `/intranet/usuarios`<br>*(Tab "Año lectivo" / Escalas)* | [OK] `escalas_calificacion` | [OK] `GET/POST /api/v1/school/scales` | [OK] `CoreModuleView.tsx` (Escalas) | [PARCIAL] Conectado *(D-16)* |
| **19** | **Avisos y Notificaciones** | `/intranet/usuarios`<br>*(Tab "Avisos")* | [OK] `notificaciones`, `envios_correo` | [OK] `GET /api/v1/notifications` | [OK] `CoreModuleView.tsx` (`NoticesPanel`) | [E2E] Completo E2E |
| **20** | **Auditoría Criptográfica Hash** | `/intranet/usuarios`<br>*(Tab "Auditoría")* | [OK] `logs_auditoria` (Cadena Hash) | [OK] `GET /api/v1/audit/logs`, `/verify` | [OK] `CoreModuleView.tsx` (`AuditPanel`) | [E2E] Completo E2E |
| **21** | **Roles y Matriz RBAC** | `/intranet/usuarios`<br>*(Tab "Roles")* | [OK] `roles`, `permisos_core` | [OK] `GET/PUT /api/v1/users/:id/roles` | [OK] `CoreModuleView.tsx` (`RolesPanel`) | [E2E] Completo E2E |
| **22** | **Padrón de Apoderados** | `/intranet/usuarios`<br>*(Tab "Apoderados")* | [OK] `apoderados_estudiantes` | [OK] `GET/POST /api/v1/guardians` | [OK] `CoreModuleView.tsx` (`GuardiansPanel`) | [E2E] Completo E2E |
| **23** | **Mi Perfil y Contraseña** | `/intranet/usuarios`<br>*(Tab "Mi perfil")* | [OK] `usuarios`, `personas` | [OK] `GET/PUT /api/v1/users/me` | [OK] `CoreModuleView.tsx` (`ProfilePanel`) | [E2E] Completo E2E |

---

#### D. Zona Privada (Intranet): Squad 2 (Matrícula y Asistencia)

| N.° | Pantalla / Vista (Submódulo) | Ruta Física Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **24** | **Padrón y Matrícula Escolar** | `/intranet/asistencia`<br>*(Panel Matrícula / Padrón)* | [OK] `personas`, `matriculas` | [OK] `GET/POST /api/v1/academics/enrollments` | [OK] `AsistenciaModuleView.tsx` | [E2E] Completo E2E |
| **25** | **Asistencia de Aula y Alertas** | `/intranet/asistencia`<br>*(Panel Asistencia Aula)* | [OK] `asistencias_alumnos` | [OK] `POST /api/v1/attendance/records` | [OK] `AsistenciaModuleView.tsx` | [E2E] Completo E2E |
| **26** | **Kiosco Portería y Carnés QR** | `/intranet/asistencia`<br>*(Panel Kiosco / Carnés QR)* | [OK] `asistencias_alumnos`, `carnes` | [OK] `POST /api/v1/attendance/kiosk-scan` | [OK] `AsistenciaModuleView.tsx` (< 200ms) | [E2E] Completo E2E |
| **27** | **Practicantes SSU IS-480** | `/intranet/asistencia`<br>*(Panel Practicantes SSU)* | [OK] `asistencias_practicantes` | [OK] `GET/POST /api/v1/attendance/practicantes` | [OK] `AsistenciaModuleView.tsx` | [E2E] Completo E2E |
| **28** | **Jornada Docentes Contratados**| `/intranet/asistencia`<br>*(Panel Jornada Docente)* | [PARCIAL] `asistencias_alumnos` *(genérica)* | [PARCIAL] `GET /api/v1/attendance/docentes` | [OK] `AsistenciaModuleView.tsx` | [PARCIAL] Conectado |

---

#### E. Zona Privada (Intranet): Squad 3 (Calificaciones y Modo Excel)

| N.° | Pantalla / Vista (Submódulo) | Ruta Física Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **29** | **Planilla Ágil "Modo Excel"** | `/intranet/calificaciones`<br>*(Planilla Principal a 60 FPS)* | [OK] `squad3.gradebooks` | [OK] `GET/PATCH /api/v1/grades/batch` | [OK] `CalificacionesModuleView.tsx` | [E2E] Completo E2E |
| **30** | **Asistente Conclusiones MINEDU**| `/intranet/calificaciones`<br>*(Modal Conclusiones CNEB)* | [OK] `conclusiones_descriptivas` | [OK] `GET /api/v1/grades/conclusiones` | [OK] `CalificacionesModuleView.tsx` | [E2E] Completo E2E |
| **31** | **Evaluaciones, Tareas y Familias**| `/intranet/calificaciones`<br>*(Panel Actividades / Familias)*| [PARCIAL] `actividades_evaluativas` | [PARCIAL] `GET/POST /api/v1/grades/activities` | [OK] `CalificacionesModuleView.tsx` | [PARCIAL] Conectado |

---

#### F. Zona Privada (Intranet): Squad 4 (Analítica y Dashboards)

| N.° | Pantalla / Vista (Submódulo) | Ruta Física Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **32** | **Mapas Térmicos con Drill-Down** | `/intranet/analitica`<br>*(Pestaña "calor")* | [OK] `vm_rendimiento_seccion` | [OK] `GET /api/v1/analytics/heatmaps` | [OK] `AnaliticaModuleView.tsx` | [E2E] Completo E2E |
| **33** | **Tablero Ejecutivo y Deserción** | `/intranet/analitica`<br>*(Pestaña "desercion")* | [OK] `vm_rendimiento_seccion` | [OK] `GET /api/v1/analytics/dropout-risk`| [OK] `AnaliticaModuleView.tsx` | [E2E] Completo E2E |
| **34** | **Ficha Escolar 360° (Radar)** | `/intranet/analitica`<br>*(Modal "Ficha 360°")* | [OK] Vistas de rendimiento y asistencia | [OK] `GET /api/v1/analytics/student/:id/radar-360` | [OK] `AnaliticaModuleView.tsx` (SVG 5D) | [E2E] Completo E2E |
| **35** | **Impacto SSU y Citas de Padres** | `/intranet/analitica`<br>*(Pestaña "merito" / SSU)* | [OK] `metricas_impacto_ssu` | [OK] `GET /api/v1/analytics/ssu-impact` | [OK] `AnaliticaModuleView.tsx` | [E2E] Completo E2E |

---

#### G. Zona Privada (Intranet): Squad 5 (Secretaría Digital y Certificación)

| N.° | Pantalla / Vista (Submódulo) | Ruta Física Actual / Propuesta | BD (Tablas SQL) | Backend (API REST) | Frontend (Next.js UI) | Estado Global |
|:---:|---|---|:---:|:---:|:---:|:---:|
| **36** | **Emisión Oficial y Libretas PDF**| `/intranet/libretas`<br>*(Panel Emisión Oficial)* | [OK] `documentos_emitidos` | [OK] `POST /api/v1/documents/issue` | [OK] `SecretariaModuleView.tsx` | [E2E] Completo E2E |
| **37** | **Trámites, Certificados y SIAGIE**| `/intranet/libretas`<br>*(Panel Trámites / SIAGIE)* | [PARCIAL] `exportaciones_siagie` | [PARCIAL] `POST /api/v1/documents/siagie/export`| [OK] `SecretariaModuleView.tsx` | [PARCIAL] Conectado |

---

### 3. Balance Resumen de Implementación

| Capa Técnica | [OK] Implementado Completo | [PARCIAL] Parcial / En Proceso | [PENDIENTE] No Implementado | Total Pantallas / Vistas |
| :--- | :---: | :---: | :---: | :---: |
| **Base de Datos (BD / SQL)** | **31** (84%) | **6** (16%) | **0** (0%) | **37** |
| **Backend (Rutas / Controladores)** | **31** (84%) | **6** (16%) | **0** (0%) | **37** |
| **Frontend (Pantallas / Vistas)** | **37** (100%) | **0** (0%) | **0** (0%) | **37** |
| **Integración Global E2E** | **29** (78%) | **8** (22%) | **0** (0%) | **37** |

---

## VII. Auditoría Técnica Completa del Estado Actual (Base de Datos, Migraciones, Backend y Frontend)

Esta sección documenta la radiografía física exacta del repositorio hoy en sus tres capas ejecutables: **PostgreSQL 16 (`database/`)**, **API REST Express (`backend/src/`)** y **Módulos React/Next.js 15 (`frontend/`)**.

---

### 1. Inventario de Migraciones SQL Ejecutables (`database/migrations/`)

El sistema gestiona su esquema mediante `node-pg-migrate` con **15 migraciones secuenciales activas** y **1 migración opt-in de contrato (*contract*)**:

| N.° | Archivo de Migración | Squad | Propósito y Objetos Creados / Modificados |
| :---: | :--- | :---: | :--- |
| **1** | `20261022000000_baseline_consolidado.sql` | Todos | Línea base histórica (copia de `init/01_esquema_consolidado.sql`): crea las 35 tablas iniciales, `vm_rendimiento_seccion` y triggers base. |
| **2** | `20261022000100_baseline_squad3.sql` | S3 | Esquema `squad3` con las tablas `squad3.gradebooks` y `squad3.grade_audit_history` para la planilla Modo Excel (M8). |
| **3** | `20261022010000_s1_contexto_y_roles.sql` | S1 | Funciones de contexto RLS (`app_tenant_id()`, `app_user_id()`), `fn_set_updated_at()`, `fn_bloquear_modificacion()` y rol `sms_app`. |
| **4** | `20261022010100_s1_nucleo_identidad.sql` | S1 | Tabla canónica `personas` (cifrado AES-256-GCM + índice ciego HMAC), normalización de `usuarios`, `usuario_roles`, apoderados y consentimientos. |
| **5** | `20261022010200_s1_nucleo_institucion_calendario.sql` | S1 | Tablas `configuracion_institucional`, `sedes`, `dias_no_lectivos`, `escalas_calificacion` y `rangos_escala`. |
| **6** | `20261022010300_s2_nucleo_estructura_academica.sql` | S2 | Tablas `cursos`, `competencias`, `plan_estudios`, `carga_lectiva` y normalización de `grados_secciones` y `matriculas`. |
| **7** | `20261022010400_s1_nucleo_auditoria.sql` | S1 | Tabla `logs_auditoria` particionada mensualmente con cadena criptográfica SHA-256 (`fn_registrar_auditoria`, `fn_verificar_cadena_auditoria`). |
| **8** | `20261022010500_s1_rls_y_permisos.sql` | S1 | Activación de **Row-Level Security (RLS)** (`ENABLE/FORCE ROW LEVEL SECURITY`) en todas las tablas con `tenant_id` y permisos del rol `sms_app`. |
| **9** | `20261023182000_s1_acceso_y_notificaciones.sql` | S1 | Tablas `sesiones_usuario` (revocación y rotación de refresh tokens) y `enlaces_acceso` (tokens de un solo uso para activación y recuperación). |
| **10** | `20261023190000_s1_rbac_y_cola.sql` | S1 | Catálogo RBAC (`permisos_core`, `rol_permisos_core`) y mejoras en la cola de `envios_correo`. |
| **11** | `20261103000100_s5_correo_seguridad_obligatorio.sql` | S1 | Restricciones e índices para correo de seguridad obligatorio en cuentas de personal y recuperación. |
| **12** | `20261103000200_s5_fuente_ficha_apoderados.sql` | S1/S2 | Tabla `fichas_apoderados_verificados` como fuente autoritativa del vínculo familiar antes de activar cuentas de apoderados (RF-75). |
| **13** | `20261103000300_s5_auditoria_historial_notas.sql` | S1/S3 | Integración de trazabilidad entre `logs_auditoria` y el historial de rectificación de calificaciones (RF-66). |
| **14** | `20261103000400_s6_plano_control.sql` | S1 | Tablas `tenant_config_operativa`, `operaciones_tenant` y función `fn_resolver_institucion(p_codigo)` para gobierno multi-tenant (RF-07). |
| **15** | `20261116224500_s7_login_silencioso_roles_dinamicos.sql` | S1 | Tablas `permisos_dinamicos`, `roles_dinamicos`, `rol_dinamico_permisos`, `usuario_roles_dinamicos` y `fn_resolver_tenant_silencioso()`. |
| **16** | `contract/20261102170000_s1_contract_identidad_usuarios.sql` | S1 | *(Opt-in)* Retirada definitiva de columnas DNI legadas en `usuarios` tras verificar respaldo y backfill en `personas`. |

---

### 2. Auditoría Completa de Tablas y Vistas en PostgreSQL (52 Objetos de Datos)

#### A. Esquema `public` — Núcleo, Seguridad, Identidad, RBAC y Multi-Tenant (Squad 1: M1, M2, M3, M12)

| N.° | Tabla / Objeto SQL | Módulo | Aislamiento RLS | Descripción y Columnas Clave | Estado Real |
| :---: | :--- | :---: | :---: | :--- | :---: |
| **1** | `instituciones` | M2/M3 | Raíz de Tenant | Planteles/colegios registrados (`id`, `codigo_modular`, `nombre`, `ugel`, `activo`). | Activa |
| **2** | `configuracion_institucional` | M3 | `tenant_id` | Membrete, lema, escudos, firma digital del director y parámetros por institución (RF-14). | Activa |
| **3** | `sedes` | M2 | `tenant_id` | Locales físicos de la institución (`codigo`, `nombre`, `direccion`, `principal`) (RF-07). | Activa |
| **4** | `tenant_config_operativa` | M2 | `tenant_id` | Estado operativo del inquilino, límites y banderas de mantenimiento. | Activa |
| **5** | `operaciones_tenant` | M2/M12 | `tenant_id` | Bitácora de operaciones de plano de control multi-tenant. | Activa |
| **6** | `personas` | M2/M12 | `tenant_id` | Identidad civil canónica: `documento_cifrado` (AES-256-GCM), `documento_hash` (HMAC ciego), nombres (RF-68). | Activa |
| **7** | `usuarios` | M1/M2 | `tenant_id` | Credenciales (`persona_id`, `username`, `email`, `password_hash`, `bloqueado_hasta`, `activo`). | Activa |
| **8** | `roles` | M1 | Global / Catálogo | Roles fijos del sistema (`SUPERADMIN`, `DIRECTIVO`, `DOCENTE`, `SECRETARIA`, `APODERADO`, etc.). | Activa |
| **9** | `usuario_roles` | M1/M2 | `tenant_id` | Asignación N:M de roles base a usuarios por institución. | Activa |
| **10** | `permisos_core` | M1 | Global / Catálogo | Catálogo de permisos atómicos (`users:read`, `users:manage`, `roles:manage`, `audit:read`, etc.). | Activa |
| **11** | `rol_permisos_core` | M1 | Global / Catálogo | Mapeo de permisos del núcleo por rol base. | Activa |
| **12** | `roles_dinamicos` | M1 | `tenant_id` | Roles personalizados creados por institución con alcance jerárquico (RF-04, RF-73). | Activa |
| **13** | `permisos_dinamicos` | M1 | `tenant_id` | Permisos granulares asociables a roles dinámicos en tiempo de ejecución. | Activa |
| **14** | `rol_dinamico_permisos` | M1 | `tenant_id` | Relación N:M entre roles dinámicos y sus permisos habilitados. | Activa |
| **15** | `usuario_roles_dinamicos` | M1/M2 | `tenant_id` | Asignación de roles dinámicos a usuarios específicos del plantel. | Activa |
| **16** | `sesiones_usuario` | M1 | `tenant_id` | Sesiones JWT activas (`refresh_jti`, `ip`, `user_agent`, `expires_at`, `revoked_at`) (RF-01, RF-02). | Activa |
| **17** | `enlaces_acceso` | M1/M2 | `tenant_id` | Tokens hash de un solo uso para activación de cuenta y reseteo de clave (RF-03, RF-05). | Activa |
| **18** | `anios_lectivos` | M3 | `tenant_id` | Años académicos (`anio`, `fecha_inicio`, `fecha_fin`, `activo`, `cerrado`) (RF-10). | Activa |
| **19** | `periodos_academicos` | M3 | `tenant_id` | Bimestres/trimestres por año lectivo con fechas de apertura y cierre (RF-11). | Activa |
| **20** | `dias_no_lectivos` | M3/M13 | `tenant_id` | Feriados y calendario cívico escolar (RF-10, RF-70). | Activa |
| **21** | `escalas_calificacion` | M3 | `tenant_id` | Definición de escalas literal CNEB (`AD, A, B, C`) y vigesimal (`0–20`) (RF-13). | Activa |
| **22** | `rangos_escala` | M3 | `tenant_id` | Reglas y fronteras de equivalencia numérica-literal por escala (RF-13, RF-46). | Activa |
| **23** | `fichas_apoderados_verificados` | M2/M4 | `tenant_id` | Fuente verificada de parentesco estudiante-apoderado para alta segura (RF-75). | Activa |
| **24** | `apoderados_estudiantes` | M2 | `tenant_id` | Vínculo activo entre usuario apoderado y estudiante matriculado (RF-75). | Activa |
| **25** | `invitaciones_apoderado` | M2 | `tenant_id` | Invitaciones emitidas a correos de apoderados para activación de cuenta. | Activa |
| **26** | `consentimientos_datos` | M2/M12 | `tenant_id` | Registro auditable de aceptación y revocación de consentimiento Ley N.° 29733. | Activa |
| **27** | `notificaciones` | M2 | `tenant_id` | Bandeja interna de notificaciones por usuario (`categoria`, `titulo`, `leido_en`) (RF-76). | Activa |
| **28** | `preferencias_notificacion` | M2 | `tenant_id` | Configuración por usuario y categoría para recepción de avisos por correo. | Activa |
| **29** | `envios_correo` | M2 | `tenant_id` | Cola transaccional SMTP con reintentos, estado y registro de fallos (RF-76). | Activa |
| **30** | `logs_auditoria` | M12 | `tenant_id` | Bitácora particionada inmutable con encadenamiento `hash_previo` → `hash_actual` (RF-65 a RF-67). | Activa |

#### B. Esquema `public` — Estructura Académica, Matrícula, Asistencia y Practicantes (Squad 2: M4, M5, M6, M7)

| N.° | Tabla / Objeto SQL | Módulo | Aislamiento RLS | Descripción y Columnas Clave | Estado Real |
| :---: | :--- | :---: | :---: | :--- | :---: |
| **31** | `grados_secciones` | M3/M4 | `tenant_id` | Niveles (`INICIAL`, `PRIMARIA`, `SECUNDARIA`), grado, letra de sección, turno, aforo y tutor (RF-12). | Activa |
| **32** | `cursos` | M4 | `tenant_id` | Áreas curriculares y asignaturas oficiales CNEB por nivel educativo (RF-17). | Activa |
| **33** | `competencias` | M4 | `tenant_id` | Competencias transversales y de área asociadas a cada curso CNEB (RF-17). | Activa |
| **34** | `plan_estudios` | M4 | `tenant_id` | Malla curricular por año lectivo, grado y curso con horas semanales (RF-17). | Activa |
| **35** | `carga_lectiva` | M4/M7 | `tenant_id` | Asignación de docente titular y practicante a cada curso y sección (RF-18). | Activa |
| **36** | `matriculas` | M4 | `tenant_id` | Matrícula formal del estudiante en una sección y año lectivo (`codigo_estudiante`, `estado`) (RF-15, RF-16). | Activa |
| **37** | `importaciones_nomina` | M4 | `tenant_id` | Historial y resumen de cargas masivas de padrón desde Excel SIAGIE (RF-78). | Activa |
| **38** | `carnes_escolares` | M5 | `tenant_id` | Carnés emitidos con payload QR firmado criptográficamente y fecha de vigencia (RF-26). | Activa |
| **39** | `asistencias_alumnos` | M5 | `tenant_id` | Registro diario en aula y portería (`PRESENTE`, `TARDANZA`, `FALTA`, `JUSTIFICADA`, `origen`) (RF-20 a RF-25). | Activa |
| **40** | `avisos_inasistencia` | M5 | `tenant_id` | Notificaciones automáticas enviadas a apoderados por falta o tardanza en portería (RF-77). | Activa |
| **41** | `asistencias_practicantes` | M6 | `tenant_id` | Marcación de ingreso/salida, horas acumuladas y validación de practicantes SSU IS-480 (RF-28 a RF-31, RF-74). | Activa |

#### C. Esquemas `squad3` y `public` — Calificaciones, Modo Excel y Evaluaciones (Squad 3: M8)

| N.° | Tabla / Objeto SQL | Módulo | Aislamiento RLS | Descripción y Columnas Clave | Estado Real |
| :---: | :--- | :---: | :---: | :--- | :---: |
| **42** | `squad3.gradebooks` | M8 | `tenant_id` | Planilla matricial JSONB/relacional de alto rendimiento para el Modo Excel y conversión dual (RF-36 a RF-46). | Activa |
| **43** | `squad3.grade_audit_history` | M8/M12 | `tenant_id` | Historial inmutable de rectificaciones y cambios celda por celda en planillas de notas (RF-43, RF-66). | Activa |
| **44** | `evaluaciones` | M8 | `tenant_id` | Rúbricas, pesos y tipos de evaluación por curso, sección y periodo académico (RF-36). | Activa |
| **45** | `calificaciones` | M8 | `tenant_id` | Notas vigesimales y literales por estudiante y evaluación (sincronizada con `routes/grades.routes.ts`) (RF-37). | Activa |
| **46** | `banco_conclusiones_cneb` | M8 | `tenant_id` | Catálogo de plantillas de conclusiones descriptivas MINEDU por nivel de logro (`AD, A, B, C`) (RF-39). | Activa |
| **47** | `conclusiones_descriptivas` | M8 | `tenant_id` | Conclusión personalizada registrada por el docente/practicante para cada alumno en el bimestre (RF-39, RF-40). | Activa |
| **48** | `actividades_evaluativas` | M8 | `tenant_id` | Calendario de tareas, prácticas y exámenes visibles para estudiantes y familias (RF-79, RF-82). | Activa |
| **49** | `importaciones_notas` | M8 | `tenant_id` | Bitácora de cargas masivas de calificaciones mediante plantillas Excel (RF-80). | Activa |
| **50** | `plazos_registro_notas` | M8/M10 | `tenant_id` | Fechas límite de llenado de notas por bimestre para control de puntualidad docente (RF-81, RF-83). | Activa |
| **51** | `alertas_docentes` | M8 | `tenant_id` | Alertas escalonadas e inmutables por vencimiento de plazos de registro de notas (RF-81). | Activa |

#### D. Esquema `public` — Analítica, Secretaría Digital y Portal Web (Squads 4 y 5: M9, M10, M11, M13)

| N.° | Tabla / Objeto SQL | Módulo | Aislamiento RLS | Descripción y Columnas Clave | Estado Real |
| :---: | :--- | :---: | :---: | :--- | :---: |
| **52** | `vm_rendimiento_seccion` | M9/M10 | Vista Materializada | Agregación precalculada de promedios, niveles de logro y riesgo por sección y curso (RF-47 a RF-55). | Activa |
| **53** | `metricas_impacto_ssu` | M10 | `tenant_id` | Indicadores de impacto y acreditación del Servicio Social Universitario IS-480 (RF-57). | Activa |
| **54** | `franjas_atencion` | M10 | `tenant_id` | Bloques horarios disponibles de docentes y tutores para atención a padres (RF-89). | Activa |
| **55** | `citas_apoderados` | M10 | `tenant_id` | Reservas de entrevistas entre apoderados y docentes con estado y acta breve (RF-89). | Activa |
| **56** | `documentos_emitidos` | M11 | `tenant_id` | Libretas, actas y certificados PDF con `hash_sha256`, `token_verificacion` QR y metadatos (RF-59 a RF-62). | Activa |
| **57** | `solicitudes_certificado` | M11 | `tenant_id` | Trámites en línea de constancias de estudio y certificados oficiales (RF-87). | Activa |
| **58** | `exportaciones_siagie` | M11 | `tenant_id` | Control de paquetes planos/Excel generados para carga homologada al SIAGIE (RF-64, RF-88). | Activa |
| **59** | `expedientes_correlativos` | M11 | `tenant_id` | Numerador secuencial anual de expedientes de Mesa de Partes Virtual (RF-86). | Activa |
| **60** | `expedientes_mesa_partes` | M11 | `tenant_id` | Solicitudes, consultas y reclamos ciudadanos con código de seguimiento público (RF-86). | Activa |
| **61** | `expedientes_movimientos` | M11 | `tenant_id` | Historial de derivaciones, respuestas y cambios de estado de cada expediente (RF-86). | Activa |
| **62** | `expedientes_adjuntos` | M11 | `tenant_id` | Metadatos y hashes de archivos adjuntos a expedientes de Mesa de Partes. | Activa |
| **63** | `comunicados_cartelera` | M13 | `tenant_id` | Avisos públicos e institucionales publicados en la cartelera digital del portal (RF-69). | Activa |
| **64** | `noticias` | M13 | `tenant_id` | Artículos, eventos y comunicados del portal web institucional con `slug` y estado (RF-84). | Activa |
| **65** | `noticias_galeria` | M13 | `tenant_id` | Imágenes y recursos multimedia asociados a cada noticia institucional (RF-84). | Activa |
| **66** | `integraciones_redes` | M13 | `tenant_id` | Registro de sincronización y publicaciones con la página oficial de Facebook (RF-85). | Activa |

---

### 3. Funciones SQL, Triggers y Seguridad a Nivel de Motor (RLS)

| Función / Trigger SQL | Ubicación | Responsabilidad Técnica |
| :--- | :--- | :--- |
| `app_tenant_id()` / `app_user_id()` | `s1_contexto_y_roles.sql` | Leen `current_setting('app.tenant_id', true)` y `app.user_id` inyectados por `withTenant()` en cada transacción. |
| `fn_registrar_auditoria(...)` | `s1_nucleo_auditoria.sql` | `SECURITY DEFINER`: calcula `hash_actual = SHA256(hash_previo + payload)` e inserta en `logs_auditoria`. |
| `fn_verificar_cadena_auditoria()` | `s1_nucleo_auditoria.sql` | Recorre los registros de auditoría del tenant y verifica matemáticamente que ningún eslabón haya sido alterado. |
| `fn_crear_particion_auditoria()` | `s1_nucleo_auditoria.sql` | Genera particiones mensuales `logs_auditoria_YYYY_MM` para mantener consultas de auditoría en O(1) por mes. |
| `fn_resolver_institucion(p_codigo)` | `s6_plano_control.sql` | Resuelve el `UUID` del tenant a partir del código modular o identificador de sede en flujos públicos. |
| `fn_resolver_tenant_silencioso(...)` | `s7_login_silencioso...sql` | Permite autenticar usuarios por identificador único resolviendo su institución sin exponer enumeración de tenants. |
| `fn_bloquear_modificacion()` | `s1_contexto_y_roles.sql` | Trigger `BEFORE UPDATE OR DELETE` que impide alterar tablas inmutables (`logs_auditoria`, `alertas_docentes`). |
| Rol `sms_app` | `s1_rls_y_permisos.sql` | Rol de conexión del backend sin `SUPERUSER` ni `BYPASSRLS`, verificado al arranque por `assertRuntimeRole()`. |

---

### 4. Auditoría Completa de Endpoints del Backend (`backend/src/routes/`)

El servidor Express (`backend/src/app.ts`) monta **15 prefijos de ruta** servidos por **14 archivos router**, sumando **118 endpoints HTTP REST** implementados:

| Router (`backend/src/routes/`) | Prefijo Montado | Total Endpoints | Detalle de Endpoints Implementados (`Método + Ruta`) |
| :--- | :--- | :---: | :--- |
| **1. `health.routes.ts`** | `/api/v1` | **1** | `GET /health` (verifica latencia y estado de PostgreSQL + Redis). |
| **2. `auth.routes.ts`** | `/api/v1/auth` | **7** | `POST /login`, `POST /refresh-token`, `POST /forgot-password`, `POST /reset-password`, `POST /activate`, `GET /me`, `POST /logout`. |
| **3. `users.routes.ts`** | `/api/v1/users` | **21** | `GET /`, `POST /`, `PATCH /:id`, `POST /:id/invite`, `POST /:id/deactivate`, `POST /:id/reactivate`, `POST /:id/document` (unmask DNI auditado), `GET /me`, `PATCH /me`, `POST /me/change-password`, `GET /persons`, `POST /import/preview`, `POST /import/commit`, `GET /roles`, `GET /permissions`, `PUT /roles/:id/permissions`, `PUT /:id/roles`, `GET /dynamic-roles`, `POST /dynamic-roles`, `GET /dynamic-permissions`, `POST /dynamic-permissions`, `POST /:id/dynamic-roles`. |
| **4. `school.routes.ts`** | `/api/v1/school` | **17** | `GET /institution`, `PATCH /institution`, `GET /sites`, `POST /sites`, `PATCH /sites/:id`, `GET /years`, `POST /years`, `POST /years/:id/activate`, `GET /years/:id/periods`, `POST /years/:id/periods`, `POST /periods/:id/close`, `GET /years/:id/non-school-days`, `POST /years/:id/non-school-days`, `GET /years/:id/sections`, `POST /years/:id/sections`, `GET /years/:id/scales`, `POST /years/:id/scales`, `POST /scales/:id/approve`. |
| **5. `guardians.routes.ts`** | `/api/v1/guardians` | **8** | `GET /consent`, `POST /activate`, `DELETE /consent`, `GET /students`, `GET /links`, `POST /links`, `POST /invitations`, `DELETE /links/:guardianId/:studentId`. |
| **6. `notifications.routes.ts`** | `/api/v1/notifications` | **6** | `GET /`, `POST /`, `GET /unread-count`, `PATCH /:id/read`, `GET /preferences`, `PUT /preferences/:category` + canal WebSocket `/api/v1/notifications/ws`. |
| **7. `audit.routes.ts`** | `/api/v1/audit` | **3** | `GET /logs`, `GET /verify-chain`, `GET /export.pdf`. |
| **8. `academics.routes.ts`** | `/api/v1/academics` | **7** | `GET /sections`, `PATCH /sections/:id/tutor`, `GET /enrollments`, `POST /enrollments`, `PATCH /enrollments/:id/status`, `POST /enrollments/import-siagie`, `GET /enrollments/imports`. |
| **9. `attendance.routes.ts`** | `/api/v1/attendance` | **9** | `POST /qr/issue`, `GET /qr/:studentId`, `POST /scan`, `POST /sync-batch`, `PATCH /:id/justify`, `GET /records`, `POST /internships/check-in`, `PATCH /internships/:id/validate`, `GET /internships`. |
| **10. `curriculum.routes.ts`** | `/api/v1/curriculum` | **12** | `GET /courses`, `POST /courses`, `POST /courses/:courseId/competencies`, `GET /study-plans`, `POST /study-plans`, `GET /teaching-loads`, `POST /teaching-loads`, `GET /activities`, `POST /activities`, `GET /deadlines`, `POST /deadlines`, `POST /alerts/evaluate`, `GET /alerts`. |
| **11. `grades.routes.ts`** | `/api/v1/grades` | **8** | `GET /evaluations`, `POST /evaluations`, `GET /sheet`, `PATCH /batch`, `POST /publish`, `GET /conclusions/bank`, `PUT /conclusions`, `POST /import-excel`. |
| **12. `analytics.routes.ts`** | `/api/v1/analytics` | **12** | `GET /academic/heatmap`, `GET /academic/merit-ranking`, `GET /attendance/risk-dropout`, `GET /compliance/teachers`, `GET /student/:studentId/radar-360`, `GET /ssu/impact`, `PATCH /ssu/impact/:id`, `GET /appointments/slots`, `POST /appointments/slots`, `GET /appointments`, `POST /appointments`, `PATCH /appointments/:id`. |
| **13. `documents.routes.ts`** | `/api/v1/documents` | **5** | `POST /issue` (emisión con hash SHA-256), `GET /`, `GET /requests/list`, `POST /requests`, `PATCH /requests/:id/resolve`. |
| **14. `portal.routes.ts`** | `/api/v1/public` y `/api/v1/portal` | **12** | **Público (`/public`):** `GET /verify/:token`, `GET /portal/:codigoModular`, `POST /mesa-partes/submit`, `GET /mesa-partes/track/:codigo`.<br>**Intranet (`/portal`):** `GET /announcements`, `POST /announcements`, `GET /news`, `POST /news`, `GET /mesa-partes/expedientes`, `PATCH /mesa-partes/expedientes/:id/derivar`, `POST /siagie/exports`, `GET /siagie/exports`. |

---

### 5. Auditoría de Módulos del Frontend (`frontend/modules/`)

| Ubicación en `frontend/modules/` | Squad | Componentes / Archivos Clave | Estado Actual |
| :--- | :---: | :--- | :--- |
| `shared/api/` | Transversal | Cliente HTTP canónico con manejo de sobre `{ success, data, error, timestamp }` y renovación automática de Access Token. | Operativo |
| `shared/prime/` | Transversal | `PrimeProvider.tsx` y sincronización con el tema institucional `unsch-lara.css`. | Operativo |
| `landing/` | Squad 5 | `Navbar.tsx`, `Footer.tsx`, `Home.tsx` y vistas de las 9 páginas públicas en `app/(landing)/`. | Operativo |
| `intranet/` | Transversal | `IntranetHubView.tsx` (tablero central de bienvenida post-login) y vistas de autoservicio. | Operativo |
| `squads/squad_1_core/` | Squad 1 | `CoreModuleView.tsx`, `SessionProvider.tsx`, `SessionGate.tsx` (usuarios, roles, año escolar, escalas, apoderados, avisos, auditoría y perfil). | Operativo |
| `squads/squad_2_asistencia/` | Squad 2 | `AsistenciaModuleView.tsx` (matrícula, asistencia de aula, kiosco QR offline-first, carnés, practicantes SSU y jornada docente). | Operativo |
| `squads/squad_3_calificaciones/` | Squad 3 | `CalificacionesModuleView.tsx` (planilla Modo Excel 60 FPS con debounce 400ms, banco de conclusiones MINEDU y actividades). | Operativo |
| `squads/squad_4_analitica/` | Squad 4 | `AnaliticaModuleView.tsx` (mapas de calor con drill-down, tablero directivo/deserción, radar Ficha 360° SVG, impacto SSU y citas). | Operativo |
| `squads/squad_5_secretaria/` | Squad 5 | `SecretariaModuleView.tsx` y verificador público QR (emisión de libretas con SHA-256, actas, certificados, trámites y exportación SIAGIE). | Operativo |

---

## VIII. Residuos y Elementos sin Conexión (Fantasmas)

Tras auditar exhaustivamente el repositorio, la estructura de carpetas, el backend, las migraciones de base de datos y el frontend, se han identificado **archivos, carpetas fantasma, scripts huérfanos y funcionalidades desconectadas** que **no tienen relación con ninguna pantalla o vista web**.

A continuación se detalla el inventario clasificado:

### 1. Carpetas y Proyectos Fantasma / Duplicados (Código Muerto)

| Artefacto / Ruta | Tipo | Diagnóstico | Impacto / Estado |
| :--- | :---: | :--- | :--- |
| `backend/squad_3_calificaciones/` | Directorio completo | **Proyecto legado duplicado:** Contiene su propio `package.json`, `tsconfig.json`, `node_modules/`, `src/` y `migrations/`. Fue el microservicio prototipo inicial del Squad 3. Todo su código ya fue unificado en `backend/src/routes/grades.routes.ts` y `database/migrations/20261022000100_baseline_squad3.sql`. | **Código fantasma (Dead Code):** No es invocado por el servidor principal (`backend/src/server.ts`) ni por el frontend. Ocupa espacio innecesario. |
| `hola pericola/` | Directorio en la raíz | Carpeta residual de experimentos previos que solo contiene `.claude/settings.local.json`. | **Huérfano:** No tiene relación con el sistema ni con ninguna pantalla. |

---

### 2. Scripts de Consola / CLI (Funcionalidades de Backend sin Pantalla)

En `backend/src/scripts/` existen 7 scripts de terminal concebidos para DevOps, migraciones criptográficas o tareas por lotes, **sin interfaz de usuario**:

| Script | Finalidad Técnica | ¿Tiene Pantalla en el Sistema? |
| :--- | :--- | :---: |
| `bootstrap-admin.ts` | Crea el usuario Superadmin inicial y roles base en la base de datos. | No (Se ejecuta por terminal: `npm run seed`) |
| `seed-real-academic.ts` | Inserta 20 estudiantes reales, asignaturas, grados y notas para pruebas. | No (Script CLI de población de datos) |
| `seed-conclusions.ts` | Pobla el banco oficial de conclusiones MINEDU por competencia. | No (Script CLI de carga inicial) |
| `backfill-identities.ts` | Migra números de DNI en texto plano a formato cifrado AES-256-GCM con índice ciego (Ley 29733). | No (Script de mantenimiento criptográfico) |
| `recipher-identities.ts` | Rotación de claves criptográficas de identidades personales. | No (Mantenimiento de seguridad) |
| `tenant-control.ts` | Conmutador de inquilinos para arquitectura multi-tenant. | No (Operación CLI) |
| `verify-identity-contract.ts` | Script de prueba de validación de contratos de identidad. | No (Test unitario de terminal) |

---

### 3. Endpoints de Backend "Huérfanos" (APIs creadas sin pantalla en Frontend)

Endpoints montados en `backend/src/app.ts` que están programados pero **ninguna pantalla del frontend los consume ni los llama**:

| Endpoint Backend | Archivo Route | Motivo / Estado de Desconexión |
| :--- | :--- | :--- |
| `GET /api/v1/health` | `health.routes.ts` | Endpoint de infraestructura DevOps (utilizado por Docker/Kubernetes/Render para verificar si el servidor está vivo). **No tiene pantalla UI.** |
| `POST /api/v1/portal/news` | `portal.routes.ts` | Endpoint para crear noticias desde el backend. En el frontend solo existe la vista de lectura (`/noticias`), pero **no existe una pantalla de panel administrativo para redactar o subir noticias**. |
| `POST /api/v1/portal/feed` | `portal.routes.ts` | Endpoint para publicar comunicados en cartelera. No existe pantalla de gestión para editores en la intranet. |
| `GET /api/v1/academics/workload` | `academics.routes.ts` | Endpoint para consultar la carga lectiva horaria de profesores. No tiene vista de interfaz construida en el frontend (RF-18). |
| `POST /api/v1/documents/siagie/export` | `documents.routes.ts` | Controlador para generar paquetes de texto plano para el SIAGIE (RF-88). No tiene botón ni pantalla interactiva enlazada en el frontend. |

---

### 4. Base de Datos: Tablas y Vistas sin Pantalla en el Frontend

Tablas creadas en `database/migrations/` que no tienen interfaz de usuario conectada:

| Objeto de Base de Datos | Módulo Teórico | Situación Real |
| :--- | :---: | :--- |
| `sesiones_usuario` | M1 (Seguridad) | Usada exclusivamente a nivel interno por el middleware JWT (`authenticateJwt`) para revocación de tokens; **no existe pantalla de "Sesiones activas" para el usuario**. |
| `asistencias_practicantes` | M6 (Practicantes) | La tabla existe en el esquema, pero la pantalla de emisión de fichas PDF oficiales para la facultad de la UNSCH (RF-31) no está construida. |
| `vm_asistencia_mensual` | M9 (Analítica) | Documentada en los requisitos del Squad 4, pero **ni siquiera existe el SQL `CREATE MATERIALIZED VIEW`** en las migraciones de la base de datos (solo existe `vm_rendimiento_seccion`). |
| `expedientes_mesa_partes` | M11 (Secretaría) | Mencionada en los requerimientos de Mesa de Partes (RF-86), pero **no tiene tabla migrada en PostgreSQL** ni pantalla de seguimiento en la intranet. |
| `asistencias_docentes` | M7 (Jornada Docente) | Requisito funcional RF-32 a RF-35; **no tiene tabla creada en migraciones** y el frontend utiliza datos simulados en la pestaña "Jornada Docente". |

---

### 5. Frontend: Archivos y Elementos Sueltos

| Archivo / Elemento | Ubicación | Situación |
| :--- | :--- | :--- |
| `generate-prime-theme.mjs` | `frontend/scripts/` | Script Node de generación y sincronización de variables CSS de PrimeReact (`unsch-lara.css`). No es una pantalla. |
| Imports no utilizados en `Home.tsx` | `frontend/modules/landing/components/Home.tsx` | Íconos de Lucide (`Award`, `BookOpen`, `ShieldCheck`) importados pero nunca renderizados en el DOM (detectados por ESLint). |
| `frontend/components/index.ts` | `frontend/components/` | Archivo puente que solo reexporta 3 componentes (`Navbar`, `Footer`, `Home`) desde `@/modules/landing/`. El resto de la carpeta `components/` no contiene componentes independientes. |

---

### 6. Resumen del Diagnóstico

1. **Mayor residuo:** La carpeta `backend/squad_3_calificaciones/` es un proyecto fantasma completo que debería limpiarse o archivarse, ya que el Squad 3 opera actualmente en `backend/src/routes/grades.routes.ts`.
2. **Backoffice faltante:** El backend cuenta con endpoints (`/portal/news`, `/portal/feed`, `/documents/siagie/export`) que no tienen pantalla de administración en la intranet (son rutas de escritura sin interfaz).
3. **BD huérfana:** Hay tablas que solo operan a nivel de backend (`sesiones_usuario`) y requerimientos que carecen de tablas en BD (`asistencias_docentes`, `expedientes_mesa_partes`, `vm_asistencia_mensual`).

---

## IX. Reglas Inquebrantables y Contratos Anti-Alucinación para Agentes de IA

> [!CAUTION]
> **Lectura obligatoria antes de generar o modificar código:** Todo agente de IA que edite `frontend/`, `backend/` o `database/` **DEBE** cumplir estrictamente los 5 contratos siguientes. Violentar cualquiera de ellos rompe el aislamiento multi-tenant, el cliente HTTP del frontend o la compilación TypeScript.

---

### 1. Contratos Técnicos de Ejecución (Backend, BD y Seguridad)

#### A. Aislamiento Multi-Tenant y Row-Level Security (`withTenant` — ADR-002 / ADR-003)
- **Prohibido usar `pool.query()` directamente** para tablas de negocio con `tenant_id`. Sin contexto de sesión, PostgreSQL RLS devuelve **0 filas** o rechaza el `INSERT/UPDATE`.
- **Patrón obligatorio en `backend/src/`:**
  ```ts
  import { withTenant } from '../config/database';

  const result = await withTenant(req.user!.tenantId, req.user!.id, async (client) => {
    return client.query('SELECT * FROM matriculas WHERE anio_lectivo_id = $1', [anioId]);
  });
  ```
- **Origen único del `tenant_id`:** El `tenant_id` **NUNCA** se lee de `req.body`, `req.query` ni de cabeceras HTTP (`x-tenant-id`). Sale **exclusivamente** del token JWT verificado (`req.user.tenantId`) o, en endpoints públicos sin sesión, de `fn_resolver_institucion(codigoModular)` / `fn_resolver_tenant_silencioso()`.

#### B. Sobre Canónico de Respuesta HTTP (ADR-005)
- El cliente HTTP del frontend (`frontend/modules/shared/api/` y `useCoreSession().request`) exige que **todo endpoint** devuelva el sobre canónico:
  - **Éxito:**
    ```json
    {
      "success": true,
      "data": { "...": "..." },
      "timestamp": "2026-11-21T12:00:00.000Z"
    }
    ```
  - **Listados paginados:** `data` debe contener `{ items: [...], page, limit, total }`.
  - **Error:**
    ```json
    {
      "success": false,
      "error": {
        "code": "VALIDATION_FAILED",
        "message": "Descripción legible para el usuario",
        "details": []
      },
      "timestamp": "2026-11-21T12:00:00.000Z"
    }
    ```

#### C. Cifrado de Identidad Civil — Ley N.° 29733 (`RF-68` y `backend/src/core/identity-crypto.ts`)
- **Prohibido** almacenar o buscar números de DNI en texto plano dentro de la tabla `personas`.
- **Escritura:** Usar `encryptDocument(dni)` (`AES-256-GCM`) para poblar `documento_cifrado` y `hashDocument(dni)` (`HMAC-SHA256`) para poblar `documento_hash` + `documento_mascara` (ej. `****5678`).
- **Búsqueda exacta por DNI:** Filtrar siempre con `WHERE documento_hash = $1` pasando `hashDocument(dni)`.
- **Desenmascarado (`unmask`):** Solo permitido en `POST /api/v1/users/:id/document` con el permiso `users:unmask` y registrando motivo obligatorio en `fn_registrar_auditoria()`.

#### D. Auditoría Criptográfica Inmutable (`logs_auditoria`)
- El rol de base de datos `sms_app` **no tiene permiso `INSERT`, `UPDATE` ni `DELETE` directo** sobre `logs_auditoria`.
- Toda operación crítica debe registrar su evento dentro de la misma transacción `withTenant` invocando:
  ```sql
  SELECT fn_registrar_auditoria(
    'core',                 -- módulo
    'USER_CREATED',         -- acción
    $1::inet,               -- IP origen
    'usuarios',             -- tabla afectada
    $2::text,               -- ID del registro afectado
    $3::jsonb,              -- valor anterior (null en altas)
    $4::jsonb               -- valor nuevo
  );
  ```

---

### 2. Catálogo Exacto de Roles y Permisos RBAC en Base de Datos

> [!WARNING]
> **Prohibido inventar códigos de rol en inglés** (`ADMIN`, `TEACHER`, `STUDENT`, `PARENT`, `GUARDIAN`). Usar **exclusivamente** los 12 valores del tipo `rol_usuario_enum` y los 20 códigos de `permisos_core` sembrados en PostgreSQL:

#### A. Los 12 Roles Oficiales (`rol_usuario_enum` / Tabla `roles`)

| Código Exacto (`rol_usuario_enum`) | Nombre Oficial | Alcance y Responsabilidad en el Sistema |
| :--- | :--- | :--- |
| `SUPERADMIN` | Superadministrador | Acceso total TI, gestión de sedes, matriz RBAC y configuración de plataforma. |
| `DIRECTIVO` | Equipo Directivo | Director / Subdirectores: supervisión ejecutiva, cierre de periodos, actas, auditoría y reportes. |
| `COORDINADOR_ACADEMICO` | Coordinador Académico | Planificación curricular, apertura de periodos, escalas CNEB y supervisión de notas. |
| `SECRETARIA` | Secretaría Académica | Padrón de estudiantes, matrículas, apoderados, libretas PDF, certificados, Mesa de Partes y SIAGIE. |
| `DOCENTE` | Docente Titular / Nombrado | Planilla de notas "Modo Excel", conclusiones MINEDU, asistencia de aula y citas con padres. |
| `DOCENTE_CONTRATADO` | Docente Contratado | Planilla de notas, asistencia de aula y marcación/reporte de horas lectivas dictadas (M7). |
| `TUTOR_AULA` | Tutor de Aula | Seguimiento integral Ficha 360°, alertas de deserción, ausentismo crónico y agenda de tutoría. |
| `PRACTICANTE` | Practicante de Educación | Asistencia de aula, apoyo supervisado en borradores de notas y registro de horas SSU IS-480 (M6). |
| `AUXILIAR` | Auxiliar de Educación | Control de tardanzas, validación de justificaciones, emisión de carnés QR y apoyo disciplinario. |
| `ESTUDIANTE` | Estudiante | Consulta individual de calificaciones, actividades evaluativas y récord de asistencia. |
| `PORTERIA` | Personal de Vigilancia | Operador del Kiosco táctil Offline-First de control de ingreso por escaneo QR (`< 200 ms`). |
| `APODERADO` | Apoderado | Consulta de solo lectura de notas, tareas, asistencia y reserva de citas de sus hijos vinculados. |

#### B. Los 20 Permisos Atómicos del Núcleo (Tabla `permisos_core`)

| Código de Permiso (`requirePermission`) | Descripción Oficial | Roles que lo poseen por defecto (`rol_permisos_core`) |
| :--- | :--- | :--- |
| `profile:read-own` | Leer perfil propio | Todos los roles autenticados |
| `profile:update-own` | Actualizar perfil propio | Todos los roles autenticados |
| `users:read` | Consultar usuarios | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` |
| `users:import` | Importar usuarios (CSV/XLSX) | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` |
| `users:manage` | Crear y modificar cuentas | `SUPERADMIN`, `DIRECTIVO` |
| `users:unmask` | Consultar DNI completo con motivo | `SUPERADMIN` (protegido; no asignable a roles ordinarios) |
| `users:assign-roles` | Asignar roles a usuarios | `SUPERADMIN` |
| `roles:read` | Consultar roles y permisos | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` |
| `roles:manage` | Administrar matriz RBAC | `SUPERADMIN` |
| `school:read` | Consultar configuración escolar | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA`, `COORDINADOR_ACADEMICO` |
| `school:manage` | Administrar configuración escolar | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO` |
| `audit:read` | Consultar bitácora de auditoría | `SUPERADMIN`, `DIRECTIVO` |
| `audit:export` | Exportar auditoría firmada en PDF | `SUPERADMIN`, `DIRECTIVO` |
| `guardians:manage` | Administrar vínculos familiares | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` |
| `notifications:send` | Enviar avisos institucionales | `SUPERADMIN`, `DIRECTIVO`, `SECRETARIA` |
| `grades:read` | Consultar calificaciones | `SUPERADMIN`, `COORDINADOR_ACADEMICO`, `DOCENTE`, `DOCENTE_CONTRATADO`, `ESTUDIANTE`, `APODERADO` |
| `grades:edit` | Editar calificaciones | `SUPERADMIN`, `DOCENTE`, `DOCENTE_CONTRATADO` |
| `attendance:read` | Consultar asistencia | `SUPERADMIN`, `ESTUDIANTE`, `APODERADO` |
| `attendance:record` | Registrar asistencia | `SUPERADMIN`, `DOCENTE`, `DOCENTE_CONTRATADO` |
| `reports:read` | Consultar reportes y analítica | `SUPERADMIN`, `DIRECTIVO`, `COORDINADOR_ACADEMICO`, `DOCENTE`, `DOCENTE_CONTRATADO` |

---

### 3. Límites del Alcance / Out-of-Scope (Lo que un Agente de IA TIENE PROHIBIDO Inventar)

Conforme a `limites_y_alcance_proyecto.md`, las siguientes funcionalidades están **explícitamente excluidas** del alcance del proyecto y ningún agente debe crear tablas, rutas ni pantallas para ellas:

| Dominio Excluido (Out-of-Scope) | Motivo Institucional / Técnico | Qué hace el Sistema en su lugar (In-Scope) |
| :--- | :--- | :--- |
| **1. Pasarelas de Pago, Facturación SUNAT y Cobro de Pensiones** | Los Planteles de Aplicación "Guamán Poma de Ayala" son una institución pública dependiente de la UNSCH; no cobran mensualidades privadas ni emiten boletas electrónicas comerciales. | La matrícula (`M4`) y emisión de certificados (`M11`) son procesos estrictamente académicos y administrativos sin carrito de compras ni pasarela financiera. |
| **2. Conexión por API REST Directa con los Servidores del SIAGIE (MINEDU)** | El Ministerio de Educación del Perú (MINEDU) **no provee una API pública abierta** para escritura directa desde sistemas de terceros hacia SIAGIE. | La interoperabilidad con SIAGIE (`RF-64`, `RF-78`, `RF-88`) se realiza mediante **importación y exportación de archivos Excel / planos homologados** con validación previa. |
| **3. Integración con Hardware Biométrico Propietario (Huelleros / Torniquetes)** | No se adquiere ni mantiene hardware propietario con drivers cerrados en portería. | El control físico de portería (`RF-21`, `RF-25`, `RF-26`) opera con **lectores ópticos estándar / cámaras web** leyendo códigos QR criptográficos en el Kiosco Web Offline-First. |
| **4. Aula Virtual / LMS Completo (Videollamadas Zoom/Meet, Foros, Exámenes Online Síncronos)** | El sistema es un **ERP/SGE Académico y Administrativo**, no un LMS de educación a distancia como Moodle o Google Classroom. | En `RF-79` y `RF-82` solo se programan y publican las **fechas de tareas, prácticas y exámenes** en el calendario para conocimiento de alumnos y padres. |
| **5. Aplicaciones Móviles Nativas (iOS Swift / Android Kotlin en Tiendas)** | El alcance del SSU IS-480 contempla una plataforma web unificada sin mantenimiento de binarios en App Store / Play Store. | Toda experiencia móvil o de tablet (`RF-25`, `RF-27`) se entrega mediante **Web App Responsiva / PWA Offline-First** sobre Next.js 15 + IndexedDB. |
| **6. Planillas de Remuneraciones, AFP, ONP o Contabilidad Gubernamental SIAF** | La gestión salarial depende de la oficina de Recursos Humanos de la UNSCH / DRE Ayacucho. | El módulo `M7` (`RF-32` al `RF-35`) solo controla la **asistencia, puntualidad y cumplimiento de horas lectivas dictadas** por docentes contratados. |

---

### 4. Protocolo de Convivencia y Transición UI (`PrimeReact 10.9.9` instalado vs. `shadcn/ui` objetivo)

Para evitar errores de compilación (`Module not found`) cuando un agente edita vistas del frontend:

1. **Estado Físico Actual en `frontend/package.json`:**
   - Actualmente están instalados y compilando: `primereact ^10.9.9`, `primeicons ^7.0.0`, `lucide-react ^0.511.0`, `framer-motion ^12.15.0`, `tailwindcss ^3.4.17`, `clsx` y `tailwind-merge`.
   - El tema global de PrimeReact vive en `frontend/app/themes/unsch-lara.css` y los tokens institucionales en `frontend/app/globals.css` y `frontend/tailwind.config.ts`.
2. **Regla al Editar Componentes Existentes con PrimeReact:**
   - Mientras una vista siga importando componentes de `primereact/*` (`DataTable`, `TabView`, `Dialog`, `Button`), el agente **DEBE** respetar el protocolo `primereact-guardian` (`AGENTS.md §5.1`) y ejecutar `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`.
3. **Regla al Implementar o Migrar Vistas a `shadcn/ui` ([Sección III](#iii-diseño-y-sistema-de-componentes-uiux)):**
   - Antes de importar cualquier componente desde `@/components/ui/<componente>` (ej. `@/components/ui/card`, `@/components/ui/dialog`, `@/components/ui/tabs`), el agente **DEBE verificar que el archivo exista físicamente en `frontend/components/ui/`** y que la primitiva `@radix-ui/react-*` correspondiente esté instalada en `frontend/package.json`.
   - **Prohibido** dejar un `import { ... } from '@/components/ui/...'` hacia un archivo inexistente sin crearlo primero en `frontend/components/ui/` usando `cn()` de `@/lib/utils` y las variables CSS institucionales (`--primary`, `--accent`, etc.).
   - Todo cambio de UI se valida obligatoriamente con `npm run lint` y `npm run build` en `frontend/` con **0 errores**.

---

### 5. Diccionario de Equivalencia de Endpoints (Nombre Conceptual en Tablas vs. Ruta Real en `backend/src/routes/`)

En las tablas de planificación inicial aparecen algunos nombres resumidos de endpoints. Cuando un agente de IA conecte el frontend con el backend, **DEBE usar exclusivamente la Ruta Real Implementada** en `backend/src/routes/`:

| Nombre Conceptual / Resumido en Tablas | Ruta Real Implementada en `backend/src/routes/` | Archivo Router Real |
| :--- | :--- | :--- |
| `GET /api/v1/portal/feed` | `GET /api/v1/portal/announcements` *(o público `GET /api/v1/public/portal/:codigoModular`)* | `portal.routes.ts` |
| `POST /api/v1/portal/feed` | `POST /api/v1/portal/announcements` | `portal.routes.ts` |
| `GET /api/v1/public/calendar` | `GET /api/v1/school/years/:id/non-school-days` *(o incluido en `GET /api/v1/public/portal/:codigoModular`)* | `school.routes.ts` / `portal.routes.ts` |
| `GET/POST /api/v1/school/scales` | `GET /api/v1/school/years/:id/scales` y `POST /api/v1/school/years/:id/scales` | `school.routes.ts` |
| `GET /api/v1/audit/verify` | `GET /api/v1/audit/verify-chain` | `audit.routes.ts` |
| `GET/POST /api/v1/guardians` | `GET /api/v1/guardians/links`, `POST /api/v1/guardians/links` y `POST /api/v1/guardians/invitations` | `guardians.routes.ts` |
| `POST /api/v1/attendance/records` | `POST /api/v1/attendance/scan` *(individual)* o `POST /api/v1/attendance/sync-batch` *(lote)* | `attendance.routes.ts` |
| `POST /api/v1/attendance/kiosk-scan` | `POST /api/v1/attendance/scan` y `POST /api/v1/attendance/sync-batch` | `attendance.routes.ts` |
| `GET/POST /api/v1/attendance/practicantes` | `GET /api/v1/attendance/internships`, `POST /api/v1/attendance/internships/check-in` y `PATCH /api/v1/attendance/internships/:id/validate` | `attendance.routes.ts` |
| `GET /api/v1/academics/workload` | `GET /api/v1/curriculum/teaching-loads` y `POST /api/v1/curriculum/teaching-loads` | `curriculum.routes.ts` |
| `GET /api/v1/grades/conclusiones` | `GET /api/v1/grades/conclusions/bank` y `PUT /api/v1/grades/conclusions` | `grades.routes.ts` |
| `GET/POST /api/v1/grades/activities` | `GET /api/v1/curriculum/activities` y `POST /api/v1/curriculum/activities` | `curriculum.routes.ts` |
| `GET /api/v1/analytics/heatmaps` | `GET /api/v1/analytics/academic/heatmap` | `analytics.routes.ts` |
| `GET /api/v1/analytics/dropout-risk` | `GET /api/v1/analytics/attendance/risk-dropout` | `analytics.routes.ts` |
| `GET /api/v1/analytics/ssu-impact` | `GET /api/v1/analytics/ssu/impact` y `PATCH /api/v1/analytics/ssu/impact/:id` | `analytics.routes.ts` |
| `POST /api/v1/documents/siagie/export` | `POST /api/v1/portal/siagie/exports` y `GET /api/v1/portal/siagie/exports` | `portal.routes.ts` |


---

## X. Actualización 2026-11-22 — Auditoría de Rutas Activas, Huérfanas y RBAC para el Sidebar

> [!NOTE]
> Sección de solo adición. Evidencia tomada del árbol de trabajo en la rama `sebas` (commit base `35002cf1`), no de documentación previa. Fuente para rediseñar la navegación lateral (`/enterprise-sidebar`).

### 1. Stack verificado (`/iniciar-toolkit`)

| Capa | Valor real | Evidencia |
|:---|:---|:---|
| Frontend | Next.js 15.5 (App Router), React 19 | `frontend/package.json` |
| UI de la intranet | shadcn/ui + Radix (`components/ui/*`: sheet, dropdown-menu, dialog, badge…) e íconos `lucide-react` | `IntranetShell.tsx` |
| UI de Squad 3 | PrimeReact 10.9.9 (tema `unsch-lara.css`) | `modules/shared/prime/theme/` |
| Estilos | Tailwind CSS 3.4 + `tailwindcss-animate` | `tailwind.config.ts` |
| Backend | Express (`backend/src/app.ts`, 15 routers bajo `/api/v1`) | `app.ts` |

### 2. Inventario de rutas `/intranet/*` (40 `page.tsx`) vs. menú lateral

La navegación vive en `frontend/modules/intranet/mocks/hub.mock.ts` (`INTRANET_NAVIGATION_GROUPS`, 40 ítems) y se pinta en `IntranetShell.tsx`.

* **Rutas con página y con ítem de menú:** 39 de 40 ítems apuntan a un `page.tsx` existente bajo `/intranet`; el restante apunta a `/kiosco` (pantalla completa fuera del shell, existe `app/kiosco/page.tsx`).
* **Ítems de menú sin página (fantasmas):** ninguno.
* **Páginas sin ítem de menú:** `/intranet/analitica/estudiante/[id]/360` (Ficha 360°). Es una vista contextual con parámetro dinámico: se llega desde Alertas de Deserción / Mapas de Calor; **no debe ir al sidebar**.
* **Rutas fuera del shell (correcto que no estén en el sidebar):** `/login`, `/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`, las 12 rutas públicas de `(landing)` y las 10 de `(system)`.

**Redundancias de navegación detectadas** (páginas resumen que duplican hijas en el mismo menú):

| Página resumen | Duplica a | Ubicación en el sidebar (SDD-2026-017) |
|:---|:---|:---|
| `/intranet/usuarios` (Consola Integrada Core) | Personal, Roles, Apoderados, Año Escolar, Escalas, Avisos, Auditoría, Perfil | Sub-ítem «Consola integrada» de *Usuarios y roles* |
| `/intranet/asistencia` (Consola Integrada S2) | Matrícula, Asistencia, Carnés, Practicantes, Jornada | Sub-ítem «Resumen» de *Asistencia* |
| `/intranet/calificaciones` (resumen) | Planilla, Conclusiones, Actividades, Rectificaciones | Sub-ítem «Resumen» de *Calificaciones* |
| `/intranet/libretas` (resumen Secretaría) | 7 pantallas de `/intranet/secretaria/*` | Sub-ítem «Resumen» de *Documentos oficiales* |
| `/intranet/analitica` (resumen) | Mapas de Calor, Tablero, Deserción, Impacto SSU | Sub-ítem «Resumen» de *Analítica* |

> [!IMPORTANT]
> No se retiran: varios roles (PORTERIA, ESTUDIANTE, APODERADO, SECRETARIA) solo tienen acceso a la página resumen y no a sus hijas, así que quitarlas les cortaría la navegación. Quedan como primer sub-ítem del grupo; la regla 403 de `IntranetShell` sigue usando el catálogo completo (`ALL_INTRANET_NAV_ITEMS`).

### 3. Catálogo RBAC real (BD) vs. frontend

* **Roles:** los 12 de `rol_usuario_enum` coinciden en BD, backend y `ROLE_CATALOG` del frontend.
* **Permisos:** el catálogo real son los 20 códigos sembrados en `database/migrations/20261023190000_s1_rbac_y_cola.sql` (igual a la Sección IX). `/api/v1/auth` devuelve `permissions` leídos de `rol_permisos_core`.

Códigos que el frontend usa pero **no existen** en `permisos_core`:

| Código en frontend | Dónde | Equivalente real |
|:---|:---|:---|
| `users:write` | `OFFICIAL_CORE_PERMISSIONS` | `users:manage` |
| `roles:assign` | `OFFICIAL_CORE_PERMISSIONS` | `users:assign-roles` |
| `school:write`, `config:manage` | tipos y menú (Año Escolar, Escalas) | `school:manage` |
| `grades:write` | menú (Calificaciones) | `grades:edit` |
| `students:manage`, `enrollment:read/write` | menú (Matrícula, Nóminas, Carnés) | sin equivalente — S2 se protege por `requireRoles` |
| `documents:issue` | menú (Secretaría) | sin equivalente — S5 se protege por `requireRoles` |
| `notifications:read` | `OFFICIAL_CORE_PERMISSIONS` | sin equivalente — la bandeja es propia de cada usuario |

Códigos reales ausentes del frontend: `profile:update-own`, `users:manage`, `users:unmask`, `users:assign-roles`, `roles:manage`, `school:manage`, `audit:export`, `grades:edit`.

**Cómo filtra hoy el menú:** `getAuthorizedNavItemsForRole` decide por `allowedRoles` del rol activo (RF-04); los permisos solo cuentan para `SUPERADMIN`. Por eso los códigos inexistentes no ocultan ítems por error, pero son documentación engañosa. El backend aplica `requireRoles` en Squads 2–5 y `requirePermissions` en Squad 1 (`users`, `roles`, `school`, `guardians`, `notifications`, `audit`).

### 4. Pendientes que no resuelve el sidebar

> Plan de implementación detallado: [`plan-implementacion-rbac-sidebar.md`](plan-implementacion-rbac-sidebar.md) (fases F1–F7, incluye el defecto `config:manage`).

1. Alinear `OFFICIAL_CORE_PERMISSIONS` y los `requiredPermissions` del menú con los 20 códigos reales (cambio de Squad 1; afecta `navigation.types.ts`, `hub.mock.ts` y mocks de `auth.mock.ts`).
2. Contrastar `allowedRoles` de cada ítem con el `requireRoles` del endpoint que consume esa pantalla; donde difieran, el usuario ve el ítem pero recibe 403 del API.
