# Casos de Uso - Squad 2: Gestión Académica, Matrícula y Asistencia Offline-First

**Responsable Técnico:** Eduardo Sebastian Paipay Vega (`@Eduardo-Sebastian-Paipay-Vega`)  
**Rama de Desarrollo:** `feature/squad-2/academic-attendance`  
**Total de Casos de Uso:** 24 Casos de Uso Formatos UML  
**Enfoque de Arquitectura:** Académico y Asistencia Offline-First: Matrícula, Kiosco de portería con búfer local (IndexedDB), carnés QR, asistencia por WebSockets y control de horas practicantes/docentes.  

En esta carpeta se encuentra la especificación formal individual (estándar UML / Cockburn) de cada uno de los casos de uso asignados a este equipo:

---

## Diagrama General de Casos de Uso del Squad

```mermaid
flowchart LR
    Actor[("Actor Principal")]
    Actor --> CU_ACD_01("CU-ACD-01: Registro, Filiación y Actualización de Ficha de Estudiante")
    Actor --> CU_ACD_02("CU-ACD-02: Matrícula Escolar y Asignación de Estudiantes a Secciones")
    Actor --> CU_ACD_03("CU-ACD-03: Catálogo Curricular y Planes de Estudio oficiales según CNEB")
    Actor --> CU_ACD_04("CU-ACD-04: Asignación y Distribución de Carga Lectiva Docente")
    Actor --> CU_ACD_05("CU-ACD-05: Consulta y Generación de Nóminas Oficiales de Aula")
    Actor --> CU_AST_01("CU-AST-01: Registro Ordinario de Asistencia Escolar en el Aula")
    Actor --> CU_AST_02("CU-AST-02: Registro de Ingreso Físico en Modo Kiosco de Portería ('Wachiman')")
    Actor --> CU_AST_03("CU-AST-03: Gestión y Justificación Formal de Inasistencias y Tardanzas")
    Actor --> CU_AST_04("CU-AST-04: Consolidación y Consulta del Récord de Asistencia por Estudiante")
    Actor --> CU_AST_05("CU-AST-05: Detección y Generación de Alertas por Ausentismo Crónico")
    Actor --> CU_AST_06("CU-AST-06: Operar Kiosco de Portería en Modo Offline-First y Sincronización Diferida")
    Actor --> CU_AST_07("CU-AST-07: Generación y Emisión Masiva de Carnés Escolares con Código QR Criptográfico")
    Actor --> CU_AST_08("CU-AST-08: Toma Rápida en App Móvil y Difusión en Tiempo Real vía WebSockets")
    Actor --> CU_PRA_01("CU-PRA-01: Registro Diario de Jornada y Permanencia de Practicantes EPIS-UNSCH")
    Actor --> CU_PRA_02("CU-PRA-02: Asignación de Docente Guía y Asesor Institucional")
    Actor --> CU_PRA_03("CU-PRA-03: Cómputo Acumulado de Horas Efectivas de Prácticas Universitarias")
    Actor --> CU_PRA_04("CU-PRA-04: Emisión de Fichas Oficiales de Prácticas para la UNSCH")
    Actor --> CU_PRA_05("CU-PRA-05: Conformidad y Validación Periódica de Horas por el Docente Tutor")
    Actor --> CU_DOC_01("CU-DOC-01: Registro y Marcación de Horas Lectivas de Docentes Contratados")
    Actor --> CU_DOC_02("CU-DOC-02: Registro de Justificaciones y Reprogramación de Clases Docentes")
    Actor --> CU_DOC_03("CU-DOC-03: Consolidación Mensual de Cumplimiento de Horas Lectivas Dictadas")
    Actor --> CU_DOC_04("CU-DOC-04: Supervisión y Monitoreo de Cobertura y Puntualidad de Clases")
    Actor --> CU_AST_09("CU-AST-09: Aviso Automático de Inasistencias y Tardanzas al Apoderado")
    Actor --> CU_ACD_06("CU-ACD-06: Importación Masiva de Estudiantes y Matrícula desde Nóminas Excel (Formato SIAGIE)")
```

---

## Catálogo de Casos de Uso (.md Individuales)

| Caso de Uso | Requisito Asignado | Nombre del Caso de Uso | Nivel de Frecuencia |
|---|---|---|---|
| [CU-ACD-01](cu-acd-01.md) | [RF-15](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-15.md) | Registro, Filiación y Actualización de Ficha de Estudiante | Alta (En periodos de inscripción) |
| [CU-ACD-02](cu-acd-02.md) | [RF-16](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-16.md) | Matrícula Escolar y Asignación de Estudiantes a Secciones | Alta (Fase de matrícula) |
| [CU-ACD-03](cu-acd-03.md) | [RF-17](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-17.md) | Catálogo Curricular y Planes de Estudio oficiales según CNEB | Baja |
| [CU-ACD-04](cu-acd-04.md) | [RF-18](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-18.md) | Asignación y Distribución de Carga Lectiva Docente | Media |
| [CU-ACD-05](cu-acd-05.md) | [RF-19](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-19.md) | Consulta y Generación de Nóminas Oficiales de Aula | Alta |
| [CU-AST-01](cu-ast-01.md) | [RF-20](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-20.md) | Registro Ordinario de Asistencia Escolar en el Aula | Diaria (Al inicio de cada jornada) |
| [CU-AST-02](cu-ast-02.md) | [RF-21](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-21.md) | Registro de Ingreso Físico en Modo Kiosco de Portería ('Wachiman') | Muy Alta (Pico de 7:15 AM a 8:00 AM) |
| [CU-AST-03](cu-ast-03.md) | [RF-22](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-22.md) | Gestión y Justificación Formal de Inasistencias y Tardanzas | Media |
| [CU-AST-04](cu-ast-04.md) | [RF-23](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-23.md) | Consolidación y Consulta del Récord de Asistencia por Estudiante | Alta |
| [CU-AST-05](cu-ast-05.md) | [RF-24](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-24.md) | Detección y Generación de Alertas por Ausentismo Crónico | Diaria (Al finalizar la toma de asistencia) |
| [CU-AST-06](cu-ast-06.md) | [RF-25](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-25.md) | Operar Kiosco de Portería en Modo Offline-First y Sincronización Diferida | Alta (En contingencias de corte de internet en portería) |
| [CU-AST-07](cu-ast-07.md) | [RF-26](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-26.md) | Generación y Emisión Masiva de Carnés Escolares con Código QR Criptográfico | Baja (Inicio de año escolar) |
| [CU-AST-08](cu-ast-08.md) | [RF-27](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-27.md) | Toma Rápida en App Móvil y Difusión en Tiempo Real vía WebSockets | Diaria (Primera hora de clases) |
| [CU-PRA-01](cu-pra-01.md) | [RF-28](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-28.md) | Registro Diario de Jornada y Permanencia de Practicantes EPIS-UNSCH | Diaria (Entrada y Salida de turno) |
| [CU-PRA-02](cu-pra-02.md) | [RF-29](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-29.md) | Asignación de Docente Guía y Asesor Institucional | Baja (Inicio de ciclo universitario) |
| [CU-PRA-03](cu-pra-03.md) | [RF-30](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-30.md) | Cómputo Acumulado de Horas Efectivas de Prácticas Universitarias | Alta |
| [CU-PRA-04](cu-pra-04.md) | [RF-31](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-31.md) | Emisión de Fichas Oficiales de Prácticas para la UNSCH | Baja (Cierre de ciclo universitario) |
| [CU-PRA-05](cu-pra-05.md) | [RF-74](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-74.md) | Conformidad y Validación Periódica de Horas por el Docente Tutor | Semanal |
| [CU-DOC-01](cu-doc-01.md) | [RF-32](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-32.md) | Registro y Marcación de Horas Lectivas de Docentes Contratados | Diaria (Por cada bloque pedagógico) |
| [CU-DOC-02](cu-doc-02.md) | [RF-33](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-33.md) | Registro de Justificaciones y Reprogramación de Clases Docentes | Media |
| [CU-DOC-03](cu-doc-03.md) | [RF-34](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-34.md) | Consolidación Mensual de Cumplimiento de Horas Lectivas Dictadas | Mensual (Al cierre de cada mes) |
| [CU-DOC-04](cu-doc-04.md) | [RF-35](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-35.md) | Supervisión y Monitoreo de Cobertura y Puntualidad de Clases | Diaria / Continua |
| [CU-AST-09](cu-ast-09.md) | [RF-77](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-77.md) | Aviso Automático de Inasistencias y Tardanzas al Apoderado | Diaria (Al cierre de cada turno) |
| [CU-ACD-06](cu-acd-06.md) | [RF-78](../../requisitos-funcionales/squad-2-matricula-y-asistencia/rf-78.md) | Importación Masiva de Estudiantes y Matrícula desde Nóminas Excel (Formato SIAGIE) | Baja (Inicio del año escolar) |

---

## Vínculos y Trazabilidad con Fase 2

* 📋 **Requisitos Funcionales:** [Directorio de RFs del Squad](../../requisitos-funcionales/squad-2-matricula-y-asistencia/readme.md)
* 🏗️ **Arquitectura y Contratos API:** [contratos_api.md](../../../03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/contratos-api.md)
* 🗄️ **Modelado de Datos Relacional:** [esquema_datos.sql](../../../03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/esquema-datos.sql)
