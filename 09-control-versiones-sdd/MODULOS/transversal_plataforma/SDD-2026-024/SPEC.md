# Especificación del Cambio — `SDD-2026-024`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-024` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (`frontend/modules/intranet/`; toca `squad_1_core/SessionProvider.tsx`) |
| **Squad / Responsable** | Transversal (Squad 1, M1) / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-02`, `RF-04` (hub y navegación por rol); `RF-47`–`RF-58` (analítica, como fuente futura de indicadores) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría `/mock-free-audit` (Tiempo 1) del 2026-11-22 — **Fase E**, hallazgos H-13 y H-21 |

## 2. Problema o Necesidad

- **H-13** — El hub de la intranet mostraba a cualquier usuario real 4 KPIs fijos por rol (p. ej. "1,248 cuentas", "99.98 % de disponibilidad", "314 sesiones") presentados como "indicadores en tiempo real", y el encabezado y el hub mostraban el período fijo "Año Lectivo 2026-II · Bimestre III".
- **H-21** — La navegación (configuración legítima) vivía en `mocks/hub.mock.ts`, mezclada con datos de ejemplo.

## 3. Objetivo y Alcance

- **Objetivo:** que una sesión real no vea indicadores ni período inventados, y separar la navegación de los datos de ejemplo.
- **Dentro del alcance:** los archivos de `IMPLEMENTACION.md`.
- **Fuera del alcance:** definir KPIs reales por rol (contrato y fuente por indicador), endpoint común del período vigente, *dead endpoints* y retirar los archivos `mocks/`; son decisiones del líder y de los squads.

## 4. Criterios de aceptación

1. Con sesión real, el hub no muestra KPIs ni período de ejemplo; muestra un aviso de que los indicadores aún no tienen servicio.
2. En sesión simulada (`next dev`) se conservan los KPIs y el período de ejemplo.
3. La navegación se importa desde `config/navigation.config.ts` y el menú lateral funciona igual.
4. `npm run lint` (0 errores) y `npm run build` correctos en frontend.
