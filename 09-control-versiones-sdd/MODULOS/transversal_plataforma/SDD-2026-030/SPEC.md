# Especificación del Cambio — `SDD-2026-030`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-030` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR` interno: retiro del modo simulación del frontend) |
| **Módulo real** | `transversal_plataforma` (frontend de los 5 squads, intranet y portal público) |
| **Squad / Responsable** | Transversal / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | Todos los RF con pantalla. Estados honestos en `RF-40`, `RF-43`, `RF-70`, `RF-78` |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Verificado` (compilación, lint, auditores y navegador; ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | El líder vio el panel "QA SIMULATOR · DEV" con el botón "Usar Mock" en `/login` y pidió eliminar todo el modo mock |

## 2. Problema o Necesidad

Las fases A–E (`SDD-2026-020` a `SDD-2026-024`) dejaron la API real como fuente por defecto, pero el modo simulación seguía en el código: con `NODE_ENV = development` cada pantalla montaba un simulador flotante que cambiaba a datos de ejemplo, sesiones simuladas y atajos de demostración. Eso contradice la meta de un sistema sin mocks en rutas productivas y confunde a quien revisa el sistema en local.

## 3. Objetivo y Alcance

- **Objetivo:** que el frontend solo hable con la API real, en cualquier entorno.
- **Dentro del alcance:**
  - eliminar `modules/shared/mock-mode.ts`, los 13 simuladores `*DemoSimulator.tsx`, las carpetas `mocks/` (13 archivos `*.mock.ts`), los estados QA (`squad3/4/5-qa.store.ts`) y `verification-registry.ts`;
  - quitar la rama simulada de los servicios y el parámetro `mode` de sus contextos (Squads 1–5, intranet y portal);
  - quitar de `SessionProvider` la sesión simulada (`applySimulatedSession`, `isSimulatedSession`);
  - mover a `constants/` los valores reales que vivían en los mocks: escala CNEB, código modular, URL de la página oficial de Facebook, etiquetas de trámites, estados de expediente y tipos de documento;
  - mostrar un aviso "aún no disponible" donde no hay backend, en lugar de datos de ejemplo.
- **Fuera del alcance:**
  - implementar los endpoints faltantes (`RF-40`, `RF-43`, `RF-70`, lectura de archivo en `RF-78`);
  - cambios de backend o de esquema;
  - la configuración local `.claude/launch.json` (`backend-local`), que no se versiona.

## 4. Criterios de aceptación

1. No existe ningún `*.mock.ts`, `*DemoSimulator.tsx`, `mock-mode.ts` ni estado QA en `frontend/`.
2. `/login` y las páginas públicas no muestran el simulador ni el botón "Usar Mock".
3. Ningún servicio tiene rama `mode === 'mock'` ni devuelve datos de ejemplo.
4. Las funciones sin backend muestran un aviso honesto y una lista vacía.
5. `tsc`, `lint` (0 errores) y `build` del frontend; `build` y `test` del backend; `scan-mocks.mjs --strict` sin hallazgos en el producto.
