# Evidencia de Pruebas y Verificación — `SDD-2026-013`

## 1. Entorno de Verificación
| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-21` / `2026-11-22` |
| **Rama / Commit evaluado** | `sebas` / árbol de trabajo sobre `f1d89cdf`; el mismo código quedó en `b07e7d12` |
| **Servicios activos** | Backend local contra PostgreSQL de Supabase (desarrollo), sin Redis; frontend Next dev en `localhost:3002` |
| **Cuenta de prueba** | Cuenta DOCENTE de QA (credenciales fuera del repositorio) |

## 2. Comandos Ejecutados y Resultados Reales
| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Tipos Frontend | `frontend/` | `npx tsc --noEmit` | `OK` | Repetido tras el último cambio del radar |
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Aviso previo en `app/layout.tsx` |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `OK` (0 errores, 0 avisos) | — |
| Imports `primereact` | `.` | `grep -rln primereact frontend/modules/squads/squad_4_analitica` | `0 archivos` | — |
| Build Frontend | `frontend/` | `npm run build` | `No ejecutado` | `.next` compartido con servidores dev activos |

## 3. Verificación de Criterios de Aceptación
| Criterio | Estado | Evidencia observada |
|---|---|---|
| CA-1 | Cumple | La red mostró 200 en `heatmap`, `risk-dropout`, `merit-ranking?seccionId`, `compliance/teachers`, `radar-360`, `ssu/impact`, `appointments/slots` y `appointments` |
| CA-2 | Cumple | 0 archivos con `primereact` |
| CA-3 | Cumple | La API no expone el documento: se muestra `DNI ****----`; en simulación, `DNI ****5321` |
| CA-4 | Cumple | Mapa real: Secundaria 3° "B", 16.6 / A, asistencia 98%; drill-down con alumnos reales; Ficha 360° real con radar de 5 ejes; deserción con 1 010 matrículas; SSU con 5 integrantes; citas sin franjas |
| CA-5 | Cumple | Ver la tabla anterior |

## 4. Pruebas en simulación frontend
- Simulador: el pico de alertas y el botón "Ficha 360° en riesgo" navegaron a `/intranet/analitica/estudiante/mock-est-5-4/360` (verificado por script en la página).
- Resumen en simulación: promedio 13.5, asistencia 97.4%, 6 alertas altas y cuadro de mérito por sección.
- Ficha 360° simulada: KPI, historial y observación de tutoría visibles. Se detectó que las etiquetas laterales del radar se cortaban; se amplió el `viewBox` y se parten las etiquetas en líneas. La captura posterior al ajuste **no se pudo tomar**: el servidor dev se colgó compilando `/_not-found` y la sesión expiró por inactividad.
- No se probaron en navegador las escrituras de SSU ni de citas (publicar, reservar, acta). Están implementadas contra los contratos existentes; en API real se evitó escribir en la BD compartida.

## 5. Observaciones
- Con la vista Docente, la cuenta QA no tiene evaluaciones en `v_avance_registro_notas`: los KPI propios muestran 0 o "—".
- El modal de la Ficha 360° se abre por encima del `Sheet` del drill-down; Escape cierra ambos.
