# Plan Técnico de Implementación — `SDD-2026-010`

## 1. Estrategia de Diseño

1. **Motor Offline-First sobre `IndexedDB` (`utils/kiosk-offline-queue.ts`):**
   - Implementa una base de datos local `gpa_unsch_kiosco_db` (versión 1) con object store `offline_scans` (`keyPath: 'localId'`).
   - Si el entorno de navegador restringe `IndexedDB`, degrada limpiamente a `localStorage` (`sms_porteria_offline_queue_v2`), garantizando cero pérdida de marcaciones en portería.
2. **Contratos, Mocks y Servicio Adaptador (`types/kiosco-staff.types.ts`, `mocks/kiosco-staff.mock.ts`, `services/kiosco-staff.service.ts`):**
   - Conecta con los endpoints reales de `attendance.routes.ts` y provee fallback resiliente para la Pantalla 28 (`Jornada Docentes Contratados` — `RF-32` al `RF-35`).
3. **Componentes Modulares `shadcn/ui`:**
   - `KioscoPorteriaView.tsx`: Modo Kiosco Táctil con soporte tanto embebido como standalone (`/kiosco`).
   - `CarnesQrPanel.tsx`: Emisión individual y masiva de carnés con generador determinístico de matriz QR en SVG vectorial nítido.
   - `PracticantesSsuPanel.tsx`: Control de horas SSU IS-480, validación por Docente Guía y Ficha Oficial UNSCH.
   - `JornadaDocentePanel.tsx`: Control de bloques lectivos, reprogramación y semáforo de cobertura.
   - `Squad2KioscoDemoSimulator.tsx`: Barra flotante QA en `development`.

---

## 2. Estrategia de Reversión Segura en Git

```bash
git restore --source b28e9b51 -- frontend/modules/squads/squad_2_asistencia/AsistenciaModuleView.tsx
```
