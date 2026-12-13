# Evidencia de Pruebas y Verificación — `SDD-2026-012`

## 1. Entorno

| Campo | Detalle |
|---|---|
| **Fecha** | `2026-11-21` |
| **Rama / Commit** | `sebas` / árbol de trabajo sobre `f1d89cdf` (sin commit) |
| **Servicios** | Servidor `next dev` ya activo en `localhost:3000`; sin backend accesible (las llamadas reales devolvieron 401/403 / "Origen no permitido" con la sesión simulada) |
| **Sesión** | Login en modo simulación con el rol `SECRETARIA` del simulador de `/login` |

## 2. Comandos y resultados reales

| Verificación | Directorio | Comando | Resultado |
|---|---|---|---|
| Tipos | `frontend/` | `npx tsc --noEmit` | `OK` (salida 0) |
| Lint | `frontend/` | `npm run lint` | `0 errores, 1 aviso` (previo, `app/layout.tsx` `no-page-custom-font`) |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 errores, 0 avisos` · "Módulos usados: ninguno" |
| Imports `primereact` en `frontend/modules/` | `.` | `grep -rEn "from ['\"]primereact" frontend/modules` | `0` |
| Build | `frontend/` | `npm run build` | **No ejecutado**: `.next` compartido con el servidor dev activo |

## 3. Recorrido en navegador (simulación frontend)

| Caso | Resultado observado |
|---|---|
| `/intranet/secretaria/libretas` en API real | Muestra error de la API ("Origen no permitido") con Reintentar; sin caída |
| Emisión en lote de 2 alumnos | "2 emitidos · 0 con error" con huella abreviada por alumno |
| Vista previa oficial | Titular, DNI `****5539`, huella SHA-256 completa, token y enlaces |
| `/verificar/VERIFY-UNSCH-2026-11D612` en otra pestaña | "Documento Oficial Auténtico y Vigente", mismo hash. La primera carga dio 500 (`__webpack_modules__[moduleId] is not a function` en `Footer.tsx`, caché del dev server tras cambiar el layout raíz); al recargar cargó bien |
| Cuadro de mérito 5.° "A" | Podio 2-1-3 en dorado (18.60 / 17.90 / 17.40) |
| Mesa de Partes: derivar `EXP-2026-00118` | "Derivado a Coordinación Académica"; fila actualizada |
| Certificados: aprobar solicitud | Emisión sellada y apertura automática de la vista previa |
| SIAGIE: 5.° "A", III Bimestre, Notas | Lote con 5 registros, hash, aviso "1 registro sin código SIAGIE", historial actualizado |
| Resumen a 375 px | `scrollWidth` 375 = viewport (sin desborde horizontal) |
| Consola | Sin errores de JavaScript; solo 401/403 de llamadas a la API real |

## 4. Criterios de aceptación

| Criterio | Estado |
|---|---|
| CA-1 | Cumple |
| CA-2 | Cumple |
| CA-3 | Cumple (en API real, documentos sin DNI se muestran `****—`) |
| CA-4 | Cumple en el mismo navegador |
| CA-5 | Cumple; `npm run build` pendiente |

## 5. No verificado

- Flujo con backend real y cuenta SECRETARIA (emisión, resolución, derivación y SIAGIE contra PostgreSQL).
- `npm run build`.
