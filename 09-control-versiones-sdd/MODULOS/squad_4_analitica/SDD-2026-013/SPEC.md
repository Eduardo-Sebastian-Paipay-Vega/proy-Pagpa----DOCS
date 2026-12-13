# Especificación del Cambio — `SDD-2026-013`

| Campo | Valor |
|---|---|
| **ID_CAMBIO** | `SDD-2026-013` |
| **Versión objetivo** | `Sin liberar (v0.1.0-dev)` — MINOR |
| **Módulo real** | `squad_4_analitica` (M9, M10) |
| **Squad / Responsable** | Squad 4 — Analítica y Dashboards |
| **RF / CU** | `RF-47`–`RF-58`, `RF-68`, `RF-83`, `RF-89` / `CU-MAP-01`–`05`, `CU-DSH-01`–`09` |
| **Rama** | `sebas` (base `f1d89cdf`) |
| **Fecha** | 2026-11-22 |
| **Estado** | Implementado y verificado localmente; código en `b07e7d12` |
| **Registro urgente** | No |

## 1. Problema / Motivación
`AnaliticaModuleView.tsx` concentraba en un solo archivo de 673 líneas el cuadro de mérito, el mapa de calor y la detección de deserción. Tenía HTML a mano en lugar de `shadcn/ui`, KPI fijos (`90.0%`) y un modal casero de la Ficha 360°. Tampoco había rutas para las Pantallas 32–35, ni vistas de cumplimiento docente, reporte diagnóstico, impacto SSU o citas, aunque el backend ya expone esos endpoints.

## 2. Alcance
- Pantalla 32 `/intranet/analitica/mapas-calor`: mapa térmico de rendimiento y de asistencia/puntualidad, comparativa por sección (RF-50), ranking de riesgo (RF-51) y drill-down en `Sheet` (RF-49).
- Pantalla 33 `/intranet/analitica/tablero-directivo` y `/intranet/analitica/desercion`: KPI por rol (Dirección, Coordinación, Docente), alertas RF-55, cumplimiento docente RF-83 y reporte diagnóstico RF-58 imprimible.
- Pantalla 34 `/intranet/analitica/estudiante/[id]/360` y modal transversal: radar pentagonal SVG, KPI, historial y observaciones de tutoría (acuerdos de citas realizadas).
- Pantalla 35 `/intranet/analitica/impacto-ssu` y `/intranet/citas`: horas SSU IS-480 (RF-57) y agenda de citas (RF-89): publicar franja, reservar, cancelar y registrar acta.
- Adaptador dual (API real por defecto + simulación QA solo en `development`) y `Squad4AnaliticaDemoSimulator`.
- Menú del hub con las rutas granulares.

**Fuera de alcance (sin endpoint backend; la UI lo indica):**
- desglose por área curricular del mapa de calor;
- documento enmascarado del estudiante en las respuestas de analítica;
- contacto del apoderado y áreas desaprobadas en deserción;
- historial por fecha en la Ficha 360°;
- edición de la meta SSU;
- resolución del apoderado de un estudiante para que el docente lo convoque.

## 3. Criterios de aceptación
- **CA-1:** Se conservan sin cambios las llamadas a los endpoints de `analytics.routes.ts`; no se crean endpoints nuevos.
- **CA-2:** Cero imports de `primereact` en `frontend/modules/squads/squad_4_analitica/`.
- **CA-3:** RF-68: el documento solo se muestra enmascarado (`****1234`), o como `****----` cuando la API no lo expone.
- **CA-4:** Las seis rutas cargan con la API real; el drill-down y la Ficha 360° responden con datos reales.
- **CA-5:** `npx tsc --noEmit`, `npm run lint` y el auditor PrimeReact sin errores.
