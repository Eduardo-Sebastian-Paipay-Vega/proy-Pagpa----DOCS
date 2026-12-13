# Casos de Uso - Squad 3: Evaluación Pedagógica, Planilla Rápida y Motor CNEB

**Responsable Técnico:** Steve Smith Ovalle Luyo (`@steveovalle27-lgtm`)  
**Rama de Desarrollo:** `feature/squad-3/grades-engine`  
**Total de Casos de Uso:** 15 Casos de Uso Formatos UML  
**Enfoque de Arquitectura:** Calificaciones y Motor CNEB: Planilla matricial ultra-rápida ('Modo Excel'), auto-guardado en segundo plano con debounce de 400 ms, conclusiones descriptivas MINEDU, escala dual (0-20 a AD/A/B/C) y cierre de periodos.  

En esta carpeta se encuentra la especificación formal individual (estándar UML / Cockburn) de cada uno de los casos de uso asignados a este equipo:

---

## Diagrama General de Casos de Uso del Squad

```mermaid
flowchart LR
    Actor[("Actor Principal")]
    Actor --> CU_NOT_01("CU-NOT-01: Parametrización de Rúbricas y Evaluaciones por Asignatura")
    Actor --> CU_NOT_02("CU-NOT-02: Ingreso, Edición y Publicación de Calificaciones en Tiempo Real")
    Actor --> CU_NOT_03("CU-NOT-03: Planilla Ágil de Notas en Modo Matriz Rápida ('Modo Excel / Teclado')")
    Actor --> CU_NOT_04("CU-NOT-04: Asistente y Banco Estructurado de Conclusiones Descriptivas Sugeridas por Logro (MINEDU)")
    Actor --> CU_NOT_05("CU-NOT-05: Colaboración Supervisada de Practicantes en el Registro de Notas")
    Actor --> CU_NOT_06("CU-NOT-06: Cálculo Automatizado de Promedios Parciales, Bimestrales y Finales")
    Actor --> CU_NOT_07("CU-NOT-07: Cierre Oficial de Periodo Académico y Bloqueo de Modificación")
    Actor --> CU_NOT_08("CU-NOT-08: Flujo Extraordinario de Solicitud y Aprobación de Rectificación de Notas")
    Actor --> CU_NOT_09("CU-NOT-09: Consulta Inmediata y Transparente de Calificaciones para Estudiantes")
    Actor --> CU_NOT_10("CU-NOT-10: Llenado Asistido con Auto-Guardado en Segundo Plano (Debounce 400ms)")
    Actor --> CU_NOT_11("CU-NOT-11: Motor de Conversión Escala Vigesimal (0-20) a Literal CNEB (AD, A, B, C)")
    Actor --> CU_NOT_12("CU-NOT-12: Programación de Tareas, Exámenes y Actividades Evaluativas con Calendario")
    Actor --> CU_NOT_13("CU-NOT-13: Carga Masiva de Calificaciones desde Plantilla Excel Precargada")
    Actor --> CU_NOT_14("CU-NOT-14: Control de Plazos de Registro de Notas y Alertas Escalonadas a Docentes")
    Actor --> CU_NOT_15("CU-NOT-15: Consulta de Notas, Tareas y Exámenes por el Apoderado")
```

---

## Catálogo de Casos de Uso (.md Individuales)

| Caso de Uso | Requisito Asignado | Nombre del Caso de Uso | Nivel de Frecuencia |
|---|---|---|---|
| [CU-NOT-01](cu-not-01.md) | [RF-36](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-36.md) | Parametrización de Rúbricas y Evaluaciones por Asignatura | Media (Al inicio de cada periodo) |
| [CU-NOT-02](cu-not-02.md) | [RF-37](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-37.md) | Ingreso, Edición y Publicación de Calificaciones en Tiempo Real | Muy Alta |
| [CU-NOT-03](cu-not-03.md) | [RF-38](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-38.md) | Planilla Ágil de Notas en Modo Matriz Rápida ('Modo Excel / Teclado') | Muy Alta (Cierre de evaluaciones) |
| [CU-NOT-04](cu-not-04.md) | [RF-39](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-39.md) | Asistente y Banco Estructurado de Conclusiones Descriptivas Sugeridas por Logro (MINEDU) | Alta (En cada cierre de bimestre) |
| [CU-NOT-05](cu-not-05.md) | [RF-40](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-40.md) | Colaboración Supervisada de Practicantes en el Registro de Notas | Media |
| [CU-NOT-06](cu-not-06.md) | [RF-41](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-41.md) | Cálculo Automatizado de Promedios Parciales, Bimestrales y Finales | Automática e Instantánea ante cualquier cambio |
| [CU-NOT-07](cu-not-07.md) | [RF-42](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-42.md) | Cierre Oficial de Periodo Académico y Bloqueo de Modificación | Media (4 veces al año) |
| [CU-NOT-08](cu-not-08.md) | [RF-43](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-43.md) | Flujo Extraordinario de Solicitud y Aprobación de Rectificación de Notas | Baja (Casos excepcionales) |
| [CU-NOT-09](cu-not-09.md) | [RF-44](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-44.md) | Consulta Inmediata y Transparente de Calificaciones para Estudiantes | Alta |
| [CU-NOT-10](cu-not-10.md) | [RF-45](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-45.md) | Llenado Asistido con Auto-Guardado en Segundo Plano (Debounce 400ms) | Constante durante la edición de notas |
| [CU-NOT-11](cu-not-11.md) | [RF-46](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-46.md) | Motor de Conversión Escala Vigesimal (0-20) a Literal CNEB (AD, A, B, C) | Muy Alta |
| [CU-NOT-12](cu-not-12.md) | [RF-79](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-79.md) | Programación de Tareas, Exámenes y Actividades Evaluativas con Calendario | Alta (Semanal) |
| [CU-NOT-13](cu-not-13.md) | [RF-80](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-80.md) | Carga Masiva de Calificaciones desde Plantilla Excel Precargada | Alta (Cierre de evaluaciones) |
| [CU-NOT-14](cu-not-14.md) | [RF-81](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-81.md) | Control de Plazos de Registro de Notas y Alertas Escalonadas a Docentes | Diaria (Proceso programado) |
| [CU-NOT-15](cu-not-15.md) | [RF-82](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/rf-82.md) | Consulta de Notas, Tareas y Exámenes por el Apoderado | Alta |

---

## Vínculos y Trazabilidad con Fase 2

* 📋 **Requisitos Funcionales:** [Directorio de RFs del Squad](../../requisitos-funcionales/squad-3-calificaciones-y-modo-excel/readme.md)
* 🏗️ **Arquitectura y Contratos API:** [contratos_api.md](../../../03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/contratos-api.md)
* 🗄️ **Modelado de Datos Relacional:** [esquema_datos.sql](../../../03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/esquema-datos.sql)
