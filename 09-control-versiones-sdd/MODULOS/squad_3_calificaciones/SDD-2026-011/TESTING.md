# Evidencia de Pruebas y Verificación — `SDD-2026-011`

## 1. Entorno de Verificación
| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` |
| **Rama / Commit evaluado** | `sebas` / árbol de trabajo sobre `fdf9c593` (sin commit) |
| **Servicios activos** | Backend local (`npm run dev`) contra PostgreSQL de Supabase (desarrollo) vía pooler de sesión; sin Redis (sesiones en memoria); frontend Next dev en `localhost:3002` |
| **Cuenta de prueba** | Cuenta DOCENTE de QA creada para estas pruebas; sus credenciales están fuera del repositorio, en un archivo local ignorado por Git |

## 2. Comandos Ejecutados y Resultados Reales
| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Aviso previo en `app/layout.tsx`, ajeno al cambio |
| Tipos Frontend | `frontend/` | `npx tsc --noEmit` | `OK` | — |
| Build Frontend | `frontend/` | `npm run build` | `No ejecutado` tras el cambio | Se usó `tsc --noEmit` porque `.next` estaba compartido con servidores dev activos |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK` (0 errores, 0 avisos) | 0 imports de `primereact` en `squad_3_calificaciones` |
| Build Backend | `backend/` | `npm run build` | `OK` | — |
| Lint Backend | `backend/` | `npm run lint` | `0 errores, 2 avisos` | Avisos previos en `users.routes.ts` |
| Test Backend | `backend/` | `npm test` | `16/16 OK` | — |

## 3. Verificación de Criterios de Aceptación
| Criterio | Estado | Evidencia observada |
|---|---|---|
| CA-1 | Cumple | Con la cuenta DOCENTE, la planilla (Matemática, Secundaria 3.° "B", Bimestre I) cargó datos reales; `GET /grades/periods` respondió 200 |
| CA-2 | Cumple | `scrollWidth` pasó de 1624 a 1366 en un viewport de 1366 px |
| CA-3 | Cumple | Con `25`, el foco se mantuvo, `aria-invalid="true"` y título "La nota debe estar entre 0 y 20."; Escape restauró `17` |
| CA-4 | Cumple parcialmente | Ver la tabla anterior; `npm run build` del frontend no se ejecutó |

## 4. Pruebas funcionales adicionales (BD de desarrollo)
- Edición 19 → 17: literal `A`, `PATCH /grades/batch` respondió 200 y el valor quedó persistido como 17.00/A. Luego se restauró 19.00/AD; solo cambió `updated_at`.
- La entrada literal `AD` + Tab se convierte en 19/AD y se guarda. Enter baja de fila y ↑ sube.
- Conclusiones, Actividades y Rectificaciones cargan. Rectificaciones indica que el contrato backend de `RF-43` está pendiente.
- Por acuerdo, no se publicaron notas, no se cerró ningún periodo y no se importó Excel.

## 5. Incidencias de entorno no corregidas
- Refresh token: refrescos concurrentes devuelven 401 y cierran la sesión (Squad 1).
- Pooler de sesión de Supabase: cortes "Connection terminated" y consultas lentas esporádicas.
- Varios servidores Next dev compartían `frontend/.next` y provocaron un 404 ocasional.
