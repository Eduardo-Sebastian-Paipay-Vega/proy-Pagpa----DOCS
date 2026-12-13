# Especificación del Cambio — `SDD-2026-020`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-020` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `transversal_plataforma` (toca `squad_1_core`, `squad_2_asistencia`, `squad_5_secretaria` y `modules/shared`) |
| **Squad / Responsable** | Transversal / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-01` (login), `RF-23`, `RF-25` (kiosco y sync offline), `RF-60` (verificador QR público), `RF-65`, `RF-66` (bitácora y cadena SHA-256) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría `/mock-free-audit` (Tiempo 1) del 2026-11-22 — **Fase A**, hallazgos críticos H-01 a H-06 |

## 2. Problema o Necesidad

La auditoría anti-mock encontró rutas productivas que, en modo "real", mostraban o persistían datos ficticios:

- **H-01** — `syncOfflineKioskBatch` ignoraba el error de `POST /attendance/sync-batch` y luego vaciaba la cola IndexedDB: pérdida de asistencias.
- **H-02** — `processKioskScan` identificaba al alumno contra `MOCK_STUDENT_QR_CARDS` (o tomaba el primero) y enviaba al backend **el token del mock, no el QR leído**; además, cualquier error (incluido un QR inválido) se encolaba como lectura válida.
- **H-03** — `verifyInstitutionalDocument` devolvía un documento **AUTÉNTICO** del catálogo de demostración cuando el backend fallaba, y rellenaba campos ausentes con valores inventados (DNI `4521`, hash SHA-256, código modular).
- **H-04** — El verificador aceptaba como válidos los documentos "emitidos" por la simulación guardados en `localStorage`.
- **H-05** — `verifyAuditHashChain` devolvía "cadena íntegra" ante cualquier error, asumía `valid ?? true` y mostraba siempre `18420` eslabones (el backend envía `totalRecords`, no `checked`). La bitácora mostraba hashes del mock en cada fila (el endpoint no devolvía `hash_previo`/`hash_registro`) y eventos ficticios si la lista venía vacía o fallaba.
- **H-06** — `NEXT_PUBLIC_USE_MOCKS=true` en un build de producción activaba el login simulado y las sesiones con JWT ficticio.

## 3. Objetivo y Alcance

- **Objetivo:** que estas cinco rutas críticas no puedan mostrar ni persistir un dato ficticio fuera de `next dev`, y que ante un fallo muestren el error real.
- **Dentro del alcance:** los archivos listados en `IMPLEMENTACION.md`.
- **Fuera del alcance (fases B–E de la auditoría):** fallbacks `catch → MOCK_*` de usuarios, RBAC, configuración escolar y notificaciones (H-07, H-08, H-14, H-19); matrícula, carnés, SSU y jornada docente (H-09 a H-12, H-18); portal público y Mesa de partes (H-15, H-16); atajos de demostración visibles en producción (H-17, incluidos los botones de "Simulación táctil" del kiosco); KPIs del hub (H-13).

## 4. Criterios de aceptación

1. Un fallo de `sync-batch` conserva la cola; solo se retiran los registros que el backend confirmó.
2. El kiosco envía al backend el QR leído y muestra la identidad que devuelve `POST /attendance/scan`; sin red, la lectura queda "Pendiente de identificar"; un 4xx/5xx se muestra como error.
3. Con el backend caído, `/verificar/<token de demo>` no muestra ningún dictamen de autenticidad.
4. La verificación de la cadena y la bitácora usan el contrato real (`valid`, `totalRecords`, `errorIndex`; `hash_previo`, `hash_registro`) y propagan los errores.
5. En un build de producción el modo simulación es inalcanzable aunque se defina `NEXT_PUBLIC_USE_MOCKS=true`.
6. `npm run lint` (0 errores) y `npm run build` correctos en frontend; `npm run build` correcto en backend.
