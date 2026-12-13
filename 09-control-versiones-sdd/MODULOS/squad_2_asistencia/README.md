# Historial SDD — `squad_2_asistencia` (M4, M5, M6, M7)

**Responsable:** Squad 2 — Matrícula y Asistencia  
**RFs vinculados:** `RF-15`–`RF-35`, `RF-74`, `RF-77`, `RF-78`

## Rutas reales conectadas
- **Frontend:** `frontend/modules/squads/squad_2_asistencia/`, `frontend/app/(intranet)/intranet/asistencia/`
- **Backend:** `backend/src/routes/{academics,attendance,curriculum}.routes.ts`
- **Base de datos:** `database/migrations/20261022010300_s2_nucleo_estructura_academica.sql` y tablas base en `database/migrations/20261022000000_baseline_consolidado.sql`
- **Arquitectura Squad:** [`Squad 2 - Matricula y Asistencia`](../../../03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/readme.md)

## Expedientes registrados
- [`SDD-2026-009`](SDD-2026-009/SPEC.md) (2026-11-21) — Squad 2 Bloque 3A (Pantallas 24 y 25): Padrón de Matrícula con DNI enmascarado Ley N.° 29733 y control de aforo (`RF-15`, `RF-16`), Plan Curricular CNEB y Carga Docente (`RF-17`, `RF-18`), Nóminas Oficiales de Aula e Importación Excel SIAGIE con huella SHA-256 (`RF-19`, `RF-78`), Toma Diaria de Asistencia en Aula sincronizada con Portería QR (`RF-20`, `RF-27`), Alertas de Ausentismo Crónico (`RF-24`), Avisos a Apoderados (`RF-77`) y Bandeja de Justificaciones (`RF-22`, `RF-23`).
- [`SDD-2026-010`](SDD-2026-010/SPEC.md) (2026-11-21) — Squad 2 Bloque 3B (Pantallas 26, 27 y 28): Kiosco de Portería Resiliente Offline-First (`< 200 ms`) con cola `IndexedDB` + fallback `localStorage` (`/kiosco` standalone — `RF-21`, `RF-25`), Emisión de Carnés Escolares con Código QR SVG (`/intranet/asistencia/carnes` — `RF-26`), Control de Horas Efectivas Practicantes SSU IS-480 y Ficha Oficial UNSCH (`/intranet/practicantes/horas`, `/intranet/practicantes/fichas` — `RF-28`–`RF-31`, `RF-74`) y Control de Jornada de Docentes Contratados (`/intranet/docentes/jornada` — `RF-32`–`RF-35`), dejando `0` imports de `primereact` en todo `squad_2_asistencia`.
- [`SDD-2026-022`](SDD-2026-022/SPEC.md) (2026-11-22) — Fase C de `/mock-free-audit`: matrícula, asistencia de aula, carnés QR, horas SSU y jornada docente sin datos de ejemplo ni errores ocultos; secciones y años desde la API; SIAGIE sin filas de ejemplo en modo real; jornada docente sin endpoint en el backend (`RF-15`–`RF-35`, `RF-74`, `RF-78`).
- [`SDD-2026-027`](../transversal_plataforma/SDD-2026-027/SPEC.md) (2026-11-23) — `tenant_id` + RLS en carnés, asistencias, practicantes y avisos; `RF-32`–`RF-35` bloqueados hasta definir horario, contrato, reprogramación y contrato de API.
- [`SDD-2026-033`](SDD-2026-033/SPEC.md) (2026-11-23) — Centro Integral de Credenciales Institucionales (`EST`, `ADM`, `PRA`): QR real ISO/IEC 18004 (`qrcode`), fotografías en Supabase Storage (`credenciales-fotos`), exportación PNG 300 DPI, impresión en lote A4 CR80, integración en `/kiosco` y verificador público `/verificar/credencial/[codigo]`.
