# Casos de Uso - Squad 5: Secretaría Digital, Criptografía Documental y Portal Web

**Responsable Técnico:** Cesar Antonio Leon Reyna (`@cesarleon27-ai`)  
**Rama de Desarrollo:** `feature/squad-5/secretary-portal`  
**Total de Casos de Uso:** 14 Casos de Uso Formatos UML  
**Enfoque de Arquitectura:** Secretaría y Portal Web: Emisión de boletas/libretas en PDF, actas y registros auxiliares, verificación documental pública con hash SHA-256 + QR, cartelera digital y portal web institucional.  

En esta carpeta se encuentra la especificación formal individual (estándar UML / Cockburn) de cada uno de los casos de uso asignados a este equipo:

---

## Diagrama General de Casos de Uso del Squad

```mermaid
flowchart LR
    Actor[("Actor Principal")]
    Actor --> CU_REP_01("CU-REP-01: Emisión Oficial de Boletas de Información Escolar / Libretas en PDF")
    Actor --> CU_REP_02("CU-REP-02: Verificación Pública Criptográfica de Documentos mediante Hash SHA-256 y Código QR")
    Actor --> CU_REP_03("CU-REP-03: Generación del Cuadro de Mérito y Puestos de Honor Institucionales")
    Actor --> CU_REP_04("CU-REP-04: Emisión y Descarga del Registro Auxiliar Oficial y Actas Finales")
    Actor --> CU_REP_05("CU-REP-05: Reportes Consolidados de Asistencia Multiactor del Plantel")
    Actor --> CU_REP_06("CU-REP-06: Exportación de Datos en Formatos Estándar Abiertos (PDF y Excel SIAGIE)")
    Actor --> CU_PUB_01("CU-PUB-01: Cartelera Digital y Publicación de Comunicados Institucionales")
    Actor --> CU_PUB_02("CU-PUB-02: Publicación y Consulta del Calendario Cívico y Escolar Interactivo")
    Actor --> CU_PUB_03("CU-PUB-03: Navegación Pública en Portal Institucional Responsivo y Accesible")
    Actor --> CU_PUB_04("CU-PUB-04: Gestor de Noticias Institucionales con Editor, Galería y Publicación Programada")
    Actor --> CU_PUB_05("CU-PUB-05: Publicación en la Página Oficial de Facebook y Feed Integrado en el Portal")
    Actor --> CU_TRA_01("CU-TRA-01: Mesa de Partes Virtual para Solicitudes, Consultas y Quejas")
    Actor --> CU_TRA_02("CU-TRA-02: Solicitud y Emisión Rápida de Certificados y Constancias en Línea")
    Actor --> CU_REP_07("CU-REP-07: Generación de Archivos de Carga para el SIAGIE con Validación y Control de Envíos")
```

---

## Catálogo de Casos de Uso (.md Individuales)

| Caso de Uso | Requisito Asignado | Nombre del Caso de Uso | Nivel de Frecuencia |
|---|---|---|---|
| [CU-REP-01](cu-rep-01.md) | [RF-59](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-59.md) | Emisión Oficial de Boletas de Información Escolar / Libretas en PDF | Bimestral / Anual |
| [CU-REP-02](cu-rep-02.md) | [RF-60](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-60.md) | Verificación Pública Criptográfica de Documentos mediante Hash SHA-256 y Código QR | Alta |
| [CU-REP-03](cu-rep-03.md) | [RF-61](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-61.md) | Generación del Cuadro de Mérito y Puestos de Honor Institucionales | Bimestral y Anual (Clausura escolar) |
| [CU-REP-04](cu-rep-04.md) | [RF-62](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-62.md) | Emisión y Descarga del Registro Auxiliar Oficial y Actas Finales | Bimestral / Fin de Año |
| [CU-REP-05](cu-rep-05.md) | [RF-63](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-63.md) | Reportes Consolidados de Asistencia Multiactor del Plantel | Mensual |
| [CU-REP-06](cu-rep-06.md) | [RF-64](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-64.md) | Exportación de Datos en Formatos Estándar Abiertos (PDF y Excel SIAGIE) | Media |
| [CU-PUB-01](cu-pub-01.md) | [RF-69](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-69.md) | Cartelera Digital y Publicación de Comunicados Institucionales | Alta |
| [CU-PUB-02](cu-pub-02.md) | [RF-70](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-70.md) | Publicación y Consulta del Calendario Cívico y Escolar Interactivo | Alta |
| [CU-PUB-03](cu-pub-03.md) | [RF-71](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-71.md) | Navegación Pública en Portal Institucional Responsivo y Accesible | Muy Alta |
| [CU-PUB-04](cu-pub-04.md) | [RF-84](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-84.md) | Gestor de Noticias Institucionales con Editor, Galería y Publicación Programada | Media (Varias veces por semana) |
| [CU-PUB-05](cu-pub-05.md) | [RF-85](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-85.md) | Publicación en la Página Oficial de Facebook y Feed Integrado en el Portal | Media |
| [CU-TRA-01](cu-tra-01.md) | [RF-86](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-86.md) | Mesa de Partes Virtual para Solicitudes, Consultas y Quejas | Alta |
| [CU-TRA-02](cu-tra-02.md) | [RF-87](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-87.md) | Solicitud y Emisión Rápida de Certificados y Constancias en Línea | Alta (Picos a fin de año y en traslados) |
| [CU-REP-07](cu-rep-07.md) | [RF-88](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/rf-88.md) | Generación de Archivos de Carga para el SIAGIE con Validación y Control de Envíos | Bimestral (Al cierre de cada periodo) |

---

## Vínculos y Trazabilidad con Fase 2

* 📋 **Requisitos Funcionales:** [Directorio de RFs del Squad](../../requisitos-funcionales/squad-5-secretaria-y-portal-web/readme.md)
* 🏗️ **Arquitectura y Contratos API:** [contratos_api.md](../../../03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/contratos-api.md)
* 🗄️ **Modelado de Datos Relacional:** [esquema_datos.sql](../../../03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/esquema-datos.sql)
