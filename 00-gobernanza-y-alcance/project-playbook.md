# PROJECT_PLAYBOOK.md — Manual de Ingeniería, Arquitectura y Desarrollo del Proyecto

**Tipo de documento:** Software Repository Engineering Playbook  
**Propósito:** Reconocimiento técnico, documentación arquitectónica y estandarización de modificaciones seguras (Vibe Coding / SDD).  
**Principio rector:** *Comprender antes de modificar.*

---

## 00. Control Documental y Convenciones de Evidencia

| Parámetro | Valor |
| :--- | :--- |
| **Nombre del proyecto** | school-management-system |
| **Repositorio** | https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system.git |
| **Rama / Commit analizado** | `dev` @ `24be26dc` |
| **Fecha de auditoría** | 2026-12-13 |
| **Estado documental** | Borrador inicial (en validación F6) |
| **Stack detectado** | Next.js ^15.5.0, PrimeReact ^10.9.9, Tailwind CSS ^3.4.17, TypeScript ^5.8.0, Express ^4.19.2, TypeScript ^5.5.2 |

### Convenciones de evidencia obligatorias
- **CONFIRMADO:** Evidencia directa en código o configuración.
- **INFERIDO:** Deducido de la implementación sin documentación explícita.
- **NO IDENTIFICADO:** Sin evidencia suficiente.
- **PENDIENTE:** Requiere confirmación del responsable.
- **OBSOLETO:** Presente en el repo pero fuera del flujo vigente.

---

## 01. Identidad y Alcance del Proyecto
- **Problema y objetivo:** `[PENDIENTE — completar en F0/F1]`
- **Fuentes vivas ya detectadas en el repositorio:**
- **toolkitConfig:** `toolkit.config.json` (**CONFIRMADO**)
- **routesMap:** `docs/arquitectura/routes-map.json` (**CONFIRMADO**)
- **dbSchema:** `docs/bd/db-schema.json` (**CONFIRMADO**)
- **designTokens:** `docs/diseno/design-tokens.json` (**CONFIRMADO**)
- **seoConfig:** `docs/seo/seo-config.json` (**CONFIRMADO**)
- **screensSpec:** `docs/frontend/screens-spec.json` (**CONFIRMADO**)

## 02. Inventario Tecnológico (CONFIRMADO desde Manifiestos)
- **Manifiestos leídos:** `frontend/package.json`, `backend/package.json`
- **Tecnologías confirmadas:** Next.js ^15.5.0, PrimeReact ^10.9.9, Tailwind CSS ^3.4.17, TypeScript ^5.8.0, Express ^4.19.2, TypeScript ^5.5.2

## 03. Arquitectura de Software Real
- **Patrón real:** `[PENDIENTE — demostrar con evidencia en F2, nunca asumir por el README]`
- **Dirección de dependencias:** `Presentación → Aplicación → Dominio ← Infraestructura` *(ajustar a la realidad del repo)*

```mermaid
flowchart LR
    UI["Frontend / Presentación"] --> APP["Backend / Casos de Uso"]
    APP --> DB[("Base de Datos / Persistencia")]
```

## 04. Estructura del Repositorio y Archivos Críticos
| Directorio | Responsabilidad | ¿Modificar? | Restricciones |
| :--- | :--- | :---: | :--- |
| `/D - Base 1 - 01092026` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/SDD_VERSIONES` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/backend` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/database` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/docs` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/fotos-landing` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/frontend` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/hola pericola` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/packages` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/pagpa-docs-repo` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/scripts` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |
| `/tests` | [CONFIRMADO — describir responsabilidad] | Según alcance | Respetar arquitectura y pruebas |

## 05. Arquitectura Modular y Matriz de Dependencias
- `[PENDIENTE — inventariar módulos, puntos de entrada, entidades y prohibición de ciclos en F2]`

## 06. Flujos de Ejecución (E2E y Críticos)
- `[PENDIENTE — reconstruir en F4: arranque, CRUD real, auth, escritura, integraciones]`

## 07. Arquitectura de Base de Datos
- Fuente viva confirmada: `docs/bd/db-schema.json` y `docs/bd/DICCIONARIO_BD.md` (`/db-guardian`).

## 08. Contratos de Comunicación (API, Internos e Integraciones)
- Fuente viva confirmada: `docs/arquitectura/routes-map.json` y `docs/arquitectura/CATALOGO_RUTAS.md` (`/routes-architect`).

## 09. Frontend y Sistema de Diseño
- Tokens confirmados: `docs/diseno/design-tokens.json` (`/design-tokens-source`).

## 10. Seguridad y Control de Acceso
- `[PENDIENTE — documentar autenticación, autorización/RBAC, secretos y protección PII sin incluir credenciales reales]`

## 11. Infraestructura y Despliegue
- `[PENDIENTE — documentar entornos local/staging/prod, CI/CD, CDN y reversión]`

## 12. Estándares de Desarrollo
- Respetar convenciones existentes, no duplicar lógica, no introducir dependencias sin justificación.

## 13. Zonas Protegidas y Matriz de Permisos de Modificación
| Tipo de modificación | Política |
| :--- | :--- |
| Lectura y auditoría | Permitida |
| Corrección localizada | Según alcance autorizado |
| Cambios de arquitectura / esquema BD / dependencias | **Requiere aprobación explícita** |
| Seguridad / despliegue / commit y push | **Requiere aprobación explícita** |

## 14. Testing, Comandos Verificados y Línea Base
| Script | Comando real | Estado |
| :--- | :--- | :---: |
| `frontend:dev` | `next dev` | CONFIRMADO |
| `frontend:build` | `next build` | CONFIRMADO |
| `frontend:start` | `next start` | CONFIRMADO |
| `frontend:lint` | `eslint .` | CONFIRMADO |
| `frontend:test:e2e` | `playwright test` | CONFIRMADO |
| `frontend:theme:prime` | `node scripts/generate-prime-theme.mjs` | CONFIRMADO |
| `frontend:dev:vinext` | `vite dev --port 3000` | CONFIRMADO |
| `frontend:build:vinext` | `vite build` | CONFIRMADO |
| `frontend:build:vinext:staging` | `node -e "const {execSync}=require('node:child_process'); execSync('npm run build:vinext', {stdio:'inherit', env:{...process.env, CLOUDFLARE_ENV:'staging'}})"` | CONFIRMADO |
| `frontend:worker:types` | `wrangler types` | CONFIRMADO |
| `frontend:worker:check` | `tsc -p tsconfig.worker.json` | CONFIRMADO |
| `frontend:worker:dev` | `wrangler dev --config dist/server/wrangler.json --port 8788` | CONFIRMADO |
| `frontend:worker:deploy` | `wrangler deploy --config dist/server/wrangler.json` | CONFIRMADO |
| `backend:build` | `tsc` | CONFIRMADO |
| `backend:start` | `node dist/server.js` | CONFIRMADO |

- **Línea base registrada:** `docs/engineering/baseline.json` (archivos modificados preexistentes al auditar: **113**).

## 15. Flujo Estándar de Modificación (Fases 0–9)
Seguir obligatoriamente: `0 Delimitar → 1 Auditar → 2 Mapa de Impacto → 3 Diseñar → 4 Autorización → 5 Implementar → 6 Validar → 7 Revisar git diff → 8 Documentar → 9 Integrar (con permiso)`.

## 16. Deuda Técnica y Riesgos (`DT-XXX`)
| ID | Problema | Impacto | Prioridad | Evidencia | Estado |
| :--- | :--- | :--- | :---: | :--- | :---: |
| `DT-001` | [Registrar hallazgos reales sin corregirlos automáticamente en auditoría] | — | Media | — | Pendiente |

## 17. Decisiones Arquitectónicas (ADR)
- Registro en `docs/engineering/adr/ADR-001.md` (separar decisiones históricas de propuestas nuevas).

## 18. Criterios de Finalización del Playbook
- [ ] Stack y estructura confirmados · [ ] Patrón real y capas demostrados · [ ] Módulos y flujos E2E documentados · [ ] BD y contratos mapeados · [ ] Zonas protegidas, comandos y línea base validados.

## 19. Preguntas Pendientes (`P-XXX`)
| ID | Pregunta | Motivo | Responsable | Estado |
| :--- | :--- | :--- | :--- | :---: |
| `P-001` | [Registrar toda incógnita no verificable en el código] | Evitar suposiciones | Responsable | Pendiente |

## 20. Principio Final de Ingeniería
**Primero comprender. Después diseñar. Luego implementar. Finalmente validar.**
