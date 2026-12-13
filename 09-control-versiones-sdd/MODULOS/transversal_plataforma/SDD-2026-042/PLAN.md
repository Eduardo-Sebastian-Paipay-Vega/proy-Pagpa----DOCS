# Plan Técnico de Implementación — `SDD-2026-042`

## 1. Estrategia Técnica

- **Doble capa:** metadatos App Router (`robots`, `referrer`) — funcionan con `next dev`, `next build` y vinext — y cabecera `X-Robots-Tag` en el Worker `sms-web` para producción en Cloudflare.
- **Fuente única:** `frontend/lib/seo/indexing-rules.ts` define los prefijos no indexables y los de token; no importa nada (compila con `tsconfig.worker.json`, lib ES2022).
- **Herencia de metadatos:** `robots` en `app/(intranet)/layout.tsx` cubre intranet, activación y recuperación; `/login` lo sobrescribe con `follow`. Los layouts nuevos `verificar/` y `tramites/` cubren páginas cliente (`'use client'`) que no pueden exportar `metadata`.
- **Worker:** las respuestas de `/api/v1/*` se envuelven sólo para añadir `X-Robots-Tag` (se respeta `101` WebSocket). Las rutas HTML aplican `X-Robots-Tag` por prefijo en cualquier entorno; fuera de producción se mantiene el `noindex` global existente. `Referrer-Policy: no-referrer` se fuerza (no sólo "si falta") en rutas con token.
- Sin cambios de UI → el protocolo PrimeReact Guardian se limita a ejecutar su auditor.

## 2. Dependencias e Impacto Cruzado

- **Depende de:** `vinext/server/fetch-handler`, servicio `API` (`sms-api`).
- **Impacta a:** Squad 1 (login/autoservicio: sólo metadatos), Squad 2 (kiosco: sólo metadatos), Squad 5 (verificador y Mesa de Partes: metadatos + cabeceras). Sin cambio de contratos.

## 3. Riesgos y Mitigación

| Riesgo | Probabilidad / Impacto | Mitigación |
|---|---|---|
| Marcar como `noindex` una página pública del landing | Baja / Alta | Prefijos exactos con límite de segmento (`/login` ≠ `/loginx`); CA-04 |
| Romper WebSocket o streaming del proxy API | Baja / Alta | Devolver tal cual las respuestas `101`; reutilizar `response.body` sin leerlo |
| `Referrer-Policy: no-referrer` afecte Turnstile en Mesa de Partes | Baja / Media | Turnstile no depende del Referer de la página; verificar en navegador antes de desplegar |
| Ocultar `/login` de buscadores no deseado | Media / Baja | Decisión por defecto documentada; reversible en una línea |

## 4. Plan de Pruebas Previsto

- `cd frontend && npm run lint && npm run build`
- `cd frontend && npx tsc -p tsconfig.worker.json`
- `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend`
- `autopilot busqueda auditar --strict`
- Verificación HTML de los metadatos sobre la salida de `next start` / `next dev` en un puerto libre (el 3000 está ocupado por otro proyecto).

## 5. Estrategia de Reversión en Git

- **Commit base antes del cambio:** `19af9f88`
- **Reversión:** `git revert <commit_hash>` una vez confirmado; antes de confirmar: `git restore --source 19af9f88 -- <ruta>` y borrar los archivos creados en `frontend/lib/seo/`, `frontend/app/(landing)/verificar/layout.tsx` y `frontend/app/(landing)/tramites/layout.tsx`.
- Prohibido `git reset --hard`, `git push --force` o borrar ramas.
