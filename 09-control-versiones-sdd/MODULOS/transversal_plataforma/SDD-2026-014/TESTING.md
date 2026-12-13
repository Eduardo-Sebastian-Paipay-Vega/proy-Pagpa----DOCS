# Evidencia de Pruebas y Verificación — `SDD-2026-014`

## 1. Entorno
| Campo | Detalle |
|---|---|
| **Fecha** | 2026-11-22 |
| **Rama / base** | `sebas` / árbol de trabajo sobre `d4fec3f3` |
| **Servicios** | Frontend Next dev en `localhost:3002`; PGlite para la suite de BD |

## 2. Comandos y resultados reales
| Verificación | Directorio | Comando | Resultado real |
|---|---|---|---|
| Migraciones + RLS | `database/` | `npm test` | `33/33` pruebas OK, incluidas "toda tabla de public con tenant_id tiene RLS y política", "ninguna vista materializada ni partición es legible por sms_app" y "toda vista aplica RLS del invocador o filtra por tenant" |
| Build backend | `backend/` | `npm run build` | `OK` |
| Tipos frontend | `frontend/` | `npx tsc --noEmit` | `OK` (repetido tras el ajuste de tablas) |
| Lint frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` previo en `app/layout.tsx` |
| Auditor PrimeReact | `.` | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 errores, 0 avisos` |
| Rutas | `.` | `curl` a `localhost:3002` | `200` en `/intranet/{usuarios,asistencia,calificaciones,analitica,libretas,secretaria/portal,secretaria/mesa-partes,citas}` y `/kiosco` |
| `href` del hub | `frontend/` | script: cada `href` de `hub.mock.ts` → `page.tsx` existente | Todos existen (`/kiosco` está en `app/kiosco/`) |
| Build frontend | `frontend/` | `npm run build` | No ejecutado: el `.next` es compartido con el servidor dev activo |

## 3. Navegador (sesión simulada SECRETARIA, viewport 1366×860)
- **Hub:** aparece la tarjeta "Portal de Difusión: Comunicados y Noticias" y abre `/intranet/secretaria/portal`. La pestaña "Portal web" queda activa.
- **API real con sesión simulada:** la lista muestra "Inicie sesión nuevamente." (401 esperado, sin token real).
- **Simulación frontend, comunicados:**
  - el formulario vacío muestra los errores de título y contenido;
  - con datos válidos aparece "Comunicado publicado en la cartelera." y el ítem encabeza la lista.
- **Simulación frontend, noticias:**
  - el slug se genera desde el título (`jornada-de-lectura-en-ayacucho`);
  - "Guardar noticia" registra el borrador.
- **Hallazgo corregido:** a 1366 px la tabla desbordaba horizontalmente y "No publicado" se partía en dos líneas. Se pasó a `table-fixed` con columnas compactas y se verificó sin desborde.
- **Consola:** solo los 401 esperados; sin errores de React.

## 4. No verificado
- `POST /portal/announcements` y `POST /portal/news` contra la API real con una cuenta real.
- La migración sobre la base de Supabase.
- La función `fn_refrescar_asistencia_mensual()` y el trigger de auditoría de `asistencias_docentes` con datos: la suite valida el esquema y RLS, no esos flujos.
