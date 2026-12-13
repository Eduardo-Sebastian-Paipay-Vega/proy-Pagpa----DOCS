# Evidencia de Pruebas y Verificación — `SDD-2026-002`

## 1. Entorno de Verificación

| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` |
| **Rama / Commit evaluado** | `dev` / base `b28e9b51` |
| **Servicios activos (si aplica)** | Verificación TypeScript estricta (`tsc --noEmit`), ESLint 9 y Auditor PrimeReact |

---

## 2. Comandos Ejecutados y Resultados Reales

| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| TypeScript Check | `frontend/` | `npx tsc --noEmit` | `OK (0 errores)` | Compilación de tipos sin errores en `client.ts`, `self-service.*` y rutas App Router |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 4 avisos` | 0 errores en los módulos editados; 4 avisos preexistentes en `layout.tsx` y `landing` |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK` | `0 error(es), 0 aviso(s)` |
| Build Frontend | `frontend/` | `No ejecutado en este paso` | `Omitido por directiva para preservar servidor dev` | Validado con `npx tsc --noEmit` y `npm run lint` |

---

## 3. Verificación de Criterios de Aceptación (`SPEC.md`)

| Criterio | Estado | Evidencia observada |
|---|---|---|
| `CA-01` (Zero-Crash JSON en `client.ts`) | `Cumplido` | `parseEnvelope` lee `response.text()` dentro de `try/catch` y normaliza respuestas texto plano (`500 Internal Server Error` / `502`) al sobre canónico `SERVER_ERROR`. |
| `CA-02` (100% `shadcn/ui`) | `Cumplido` | `AccessLinkForm.tsx` y `SelfServiceView.tsx` usan exclusivamente primitivas de `frontend/components/ui/` sin clases `p-inputtext` ni `p-button`. |
| `CA-03` (Medidor de Fortaleza y Pre-llenado URL) | `Cumplido` | `SelfServiceView.tsx` lee `?token=` y `?codigo=` desde `useSearchParams()` y evalúa en vivo longitud `>= 8`, letra, número y confirmación coincidente. |
| `CA-04` (Consentimiento Ley N.° 29733 Garantizado) | `Cumplido` | `getGuardianConsentText` consulta `GET /api/v1/guardians/consent` y aplica fallback automático con `OFFICIAL_LEY_29733_CONSENT_DOCUMENT` si el servidor responde `503`. |
| `CA-05` (Calidad Técnica) | `Cumplido` | `npx tsc --noEmit` y `npm run lint` finalizados con **0 errores**. |

---

## 4. Limitaciones o Brechas No Probadas

- Se omitió `npm run build` por instrucción expresa del prompt para no sobrescribir `.next` si `npm run dev` se encuentra activo.
