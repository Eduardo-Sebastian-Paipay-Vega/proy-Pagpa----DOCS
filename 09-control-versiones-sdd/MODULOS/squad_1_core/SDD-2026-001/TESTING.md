# Evidencia de Pruebas y Verificación — `SDD-2026-001`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` |
| **Rama / Commit evaluado** | `dev` / base `b28e9b51` |
| **Servicios activos (si aplica)** | Compilación estática y de tipos Next.js 15.5.28 + ESLint 9 + Auditor PrimeReact |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 4 avisos` | 0 errores en los nuevos archivos `shadcn/ui` y `squad_1_core` (4 avisos preexistentes en `layout.tsx` y `landing/components/Home.tsx`) |
| Build Frontend | `frontend/` | `npm run build` | `OK` | Compilación TypeScript estricta exitosa en 8.8s; 22/22 páginas generadas (`/login`: 55.2 kB) |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK` | `0 error(es), 0 aviso(s)` sobre PrimeReact 10.9.9 |
| Lint Backend | `backend/` | `No ejecutado` | `No aplica` | Sin cambios en `backend/` |
| Build / Test Backend | `backend/` | `No ejecutado` | `No aplica` | Sin cambios en `backend/` |
| Servicio M8 | `backend/squad_3_calificaciones/` | `No ejecutado` | `No aplica` | Sin cambios en `squad_3_calificaciones/` |
| Migraciones BD | `database/` | `No ejecutado` | `No aplica` | Sin cambios en `database/` |
| Contratos OpenAPI | `packages/contracts/` | `No ejecutado` | `No aplica` | Sin cambios en `packages/contracts/` |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` (Preservación API Real) | `Cumplido` | `SessionProvider.tsx` conserva `POST /api/v1/auth/login`, `POST /api/v1/auth/refresh-token`, `POST /api/v1/auth/logout` y parseo del sobre canónico `{ success, data, error, timestamp }`. |
| `CA-02` (Validación e Interacción) | `Cumplido` | `LoginView.tsx` valida con `zod` correo institucional o DNI de 8 dígitos (`type="text"` con ceros iniciales), toggle `Eye`/`EyeOff` y detector `CapsLock`. |
| `CA-03` (Seguridad RF-01, RF-02, RF-04) | `Cumplido` | Banner `?reason=inactivity`, mensaje no enumerativo, temporizador regresivo `MM:SS` (`tabular-nums`) y `Dialog` con `RadioGroup` para cuentas multirrol. |
| `CA-04` (Simulador QA en Desarrollo) | `Cumplido` | `LoginDemoSimulator.tsx` montado tras hidratación (`mounted`) exclusivamente en `NODE_ENV === 'development'` con los 12 roles oficiales de `rol_usuario_enum`. |
| `CA-05` (Calidad Técnica) | `Cumplido` | `npm run lint` y `npm run build` finalizados con código de salida `0` y `0 errores`. |

---

## 4. Limitaciones o Brechas No Probadas

- No se ejecutaron pruebas E2E contra una instancia viva de PostgreSQL/Redis en este turno; la conexión real a `/api/v1/auth/login` se verificó a nivel de contrato TypeScript (`school-contracts`) y compilación de producción Next.js 15.
