<div align="center">

# Repositorio Maestro de Documentación — Sistema PAGPA (UNSCH)

### Planteles de Aplicación "Guamán Poma de Ayala" · Servicio Social Universitario IS-480 (2026-II)
**Fuente Única de Documentación Estandarizada y Relacionada del Ecosistema**

[![Web & API](https://img.shields.io/badge/Repo_Web_&_API-school--management--system-1B4332?style=for-the-badge&logo=github)](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system)
[![App Móvil](https://img.shields.io/badge/Repo_App_Móvil-APP--PAGPA-1D4ED8?style=for-the-badge&logo=android)](https://github.com/Eduardo-Sebastian-Paipay-Vega/APP---school-management-system---pagpa)
[![Docs](https://img.shields.io/badge/Docs_Estandarizados-11_Dominios-0F172A?style=for-the-badge&logo=readthedocs)](https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS)

</div>

---

## 1. Ecosistema Oficial de Repositorios Relacionados

| Repositorio | Responsabilidad | Rama principal | Enlace |
|---|---|---|---|
| **`proy-Pagpa----DOCS`** *(este repositorio)* | Documentación total estandarizada: Fases 1–3, 89 RF, 20 RNF, 89 CU, ADRs, SDDs, OpenAPI, Sprints, `SDD_VERSIONES` y evidencias | `main` / `dev` | [`proy-Pagpa----DOCS`](https://github.com/Eduardo-Sebastian-Paipay-Vega/proy-Pagpa----DOCS) |
| **`school-management-system`** | Código fuente Web (Next.js 15 / React 19), Backend (Express / Cloudflare Workers), BD (PostgreSQL 16 / D1) y contratos | `dev` / `main` | [`school-management-system`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system) |
| **`APP---school-management-system---pagpa`** | Aplicación móvil Android (Kotlin / Jetpack Compose) offline-first para portería, asistencia y sincronización | `main` | [`APP---school-management-system---pagpa`](https://github.com/Eduardo-Sebastian-Paipay-Vega/APP---school-management-system---pagpa) |

> [!IMPORTANT]
> Todos los enlaces internos entre documentos usan rutas relativas verificadas dentro de este repositorio, y todas las referencias hacia archivos de código fuente enlazan directamente al archivo correspondiente en GitHub.

---

## 2. Secuencia Obligatoria de Lectura (5 Fases)

1. **Fase 0 — Reglas y Fronteras (5 min):**
   - [`directivas-agentes-y-squads.md`](00-gobernanza-y-alcance/directivas-agentes-y-squads.md)
   - [`orden-lectura-obligatorio.md`](00-gobernanza-y-alcance/orden-lectura-obligatorio.md)
   - [`limites-y-alcance-proyecto.md`](00-gobernanza-y-alcance/limites-y-alcance-proyecto.md) *(Scope Freeze y Out-of-Scope)*
2. **Fase 1 — Negocio y Requerimientos (15 min):**
   - [`indice-fase-2.md`](02-ingenieria-requisitos/indice-fase-2.md)
   - [`requisitos-funcionales.md`](02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales.md) *(89 RF oficiales)*
   - [`casos-de-uso/README.md`](02-ingenieria-requisitos/casos-de-uso/README.md) *(89 Casos de Uso)*
   - [`requisitos-no-funcionales.md`](02-ingenieria-requisitos/requisitos-no-funcionales/requisitos-no-funcionales.md) *(20 RNF ISO/IEC 25010)*
3. **Fase 2 — Arquitectura y Contratos (15 min):**
   - [`stack-tecnologico-proyecto.md`](03-arquitectura-y-diseno/stack-tecnologico-proyecto.md)
   - [`arquitectura-sistema.md`](03-arquitectura-y-diseno/arquitectura-sistema.md)
   - [`requisitos-funcionales-tecnicos.md`](02-ingenieria-requisitos/requisitos-funcionales/requisitos-funcionales-tecnicos.md)
   - [`00-auditoria-inicial.md`](03-arquitectura-y-diseno/arquitectura-aplicada/00-auditoria-inicial.md) y [`matriz-rf-arquitectura.md`](02-ingenieria-requisitos/trazabilidad/matriz-rf-arquitectura.md)
4. **Fase 3 — Diseño de Detalle SDD (20 min):**
   - [`sdd-rules.md`](00-gobernanza-y-alcance/reglas-ingenieria/sdd-rules.md) y [`plantilla-sdd-ieee1016.md`](00-gobernanza-y-alcance/reglas-ingenieria/plantilla-sdd-ieee1016.md)
   - [`indice-arquitectura-sdd.md`](03-arquitectura-y-diseno/indice-arquitectura-sdd.md)
5. **Fase 4 — Trazabilidad de Cambios y Código:**
   - [`09-control-versiones-sdd/README.md`](09-control-versiones-sdd/README.md) · [`MAPA_MODULOS.md`](09-control-versiones-sdd/MAPA_MODULOS.md) · [`TRAZABILIDAD.md`](09-control-versiones-sdd/TRAZABILIDAD.md)

---

## 3. Directorio Estandarizado por Dominios

| Dominio | Carpeta | Archivos | Índice |
|---|---|---:|---|
| 00 — Gobernanza, Alcance y Reglas Maestras | `00-gobernanza-y-alcance/` | 14 | [`README.md`](00-gobernanza-y-alcance/README.md) |
| 01 — Fase 1: Antecedentes, Stakeholders y C4 Preliminar | `01-fase1-antecedentes-y-c4/` | 14 | [`README.md`](01-fase1-antecedentes-y-c4/README.md) |
| 02 — Ingeniería de Requisitos (89 RF, 20 RNF, 89 CU) | `02-ingenieria-requisitos/` | 221 | [`README.md`](02-ingenieria-requisitos/README.md) |
| 03 — Arquitectura, ADRs y Diseño de Software (SDD) | `03-arquitectura-y-diseno/` | 56 | [`README.md`](03-arquitectura-y-diseno/README.md) |
| 04 — Base de Datos, Modelo Canónico y Migraciones | `04-base-de-datos/` | 6 | [`README.md`](04-base-de-datos/README.md) |
| 05 — Contratos OpenAPI e Integración Web ↔ Móvil | `05-contratos-e-integracion-movil/` | 21 | [`README.md`](05-contratos-e-integracion-movil/README.md) |
| 06 — Cloud, Despliegue, SaaS y Optimización | `06-cloud-despliegue-y-operaciones/` | 25 | [`README.md`](06-cloud-despliegue-y-operaciones/README.md) |
| 07 — UI/UX, Tokens de Diseño y Portal Web | `07-ui-ux-y-portal/` | 43 | [`README.md`](07-ui-ux-y-portal/README.md) |
| 08 — Ejecución de Sprints, Salud y Auditorías | `08-ejecucion-sprints-y-auditorias/` | 38 | [`README.md`](08-ejecucion-sprints-y-auditorias/README.md) |
| 09 — Control Interno de Versiones y Cambios (SDD_VERSIONES) | `09-control-versiones-sdd/` | 322 | [`README.md`](09-control-versiones-sdd/README.md) |
| 10 — Activos Multimedia y Evidencias Visuales | `10-activos-multimedia-y-evidencias/` | 90 | [`README.md`](10-activos-multimedia-y-evidencias/README.md) |

---

## 4. Acceso Rápido por Squad y Cliente Móvil

| Squad / Plataforma | Requisitos | Casos de Uso | Diseño SDD | Control de Cambios |
|---|---|---|---|---|
| **Squad 1 — Core y Seguridad** | [`squad-1`](02-ingenieria-requisitos/requisitos-funcionales/squad-1-core-y-seguridad/README.md) | [`CU Squad 1`](02-ingenieria-requisitos/casos-de-uso/squad-1-core-y-seguridad/README.md) | [`sdd-squad-1.md`](03-arquitectura-y-diseno/sdd-squads/squad-1-core-y-seguridad/sdd-squad-1.md) | [`squad_1_core`](09-control-versiones-sdd/MODULOS/squad_1_core/README.md) |
| **Squad 2 — Matrícula y Asistencia** | [`squad-2`](02-ingenieria-requisitos/requisitos-funcionales/squad-2-matricula-y-asistencia/README.md) | [`CU Squad 2`](02-ingenieria-requisitos/casos-de-uso/squad-2-matricula-y-asistencia/README.md) | [`Squad 2`](03-arquitectura-y-diseno/sdd-squads/squad-2-matricula-y-asistencia/README.md) | [`squad_2_asistencia`](09-control-versiones-sdd/MODULOS/squad_2_asistencia/README.md) |
| **Squad 3 — Calificaciones y Modo Excel** | [`squad-3`](02-ingenieria-requisitos/requisitos-funcionales/squad-3-calificaciones-y-modo-excel/README.md) | [`CU Squad 3`](02-ingenieria-requisitos/casos-de-uso/squad-3-calificaciones-y-modo-excel/README.md) | [`sdd-squad-3.md`](03-arquitectura-y-diseno/sdd-squads/squad-3-calificaciones-y-modo-excel/sdd-squad-3.md) | [`squad_3_calificaciones`](09-control-versiones-sdd/MODULOS/squad_3_calificaciones/README.md) |
| **Squad 4 — Analítica y Dashboards** | [`squad-4`](02-ingenieria-requisitos/requisitos-funcionales/squad-4-analitica-y-dashboards/README.md) | [`CU Squad 4`](02-ingenieria-requisitos/casos-de-uso/squad-4-analitica-y-dashboards/README.md) | [`Squad 4`](03-arquitectura-y-diseno/sdd-squads/squad-4-analitica-y-dashboards/README.md) | [`squad_4_analitica`](09-control-versiones-sdd/MODULOS/squad_4_analitica/README.md) |
| **Squad 5 — Secretaría y Portal Web** | [`squad-5`](02-ingenieria-requisitos/requisitos-funcionales/squad-5-secretaria-y-portal-web/README.md) | [`CU Squad 5`](02-ingenieria-requisitos/casos-de-uso/squad-5-secretaria-y-portal-web/README.md) | [`Squad 5`](03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/README.md) | [`squad_5_secretaria`](09-control-versiones-sdd/MODULOS/squad_5_secretaria/README.md) |
| **App Móvil (Android Kotlin)** | [`contrato-web-a-movil.md`](05-contratos-e-integracion-movil/contrato-web-a-movil.md) | [`auditoria-offline.md`](05-contratos-e-integracion-movil/auditoria-arquitectura-web-mobile-offline.md) | [`app-movil/README.md`](05-contratos-e-integracion-movil/app-movil/README.md) | [`plan-implementacion-movil.md`](05-contratos-e-integracion-movil/app-movil/plan-implementacion-movil.md) |

---

## 5. Sincronización y Validación Automática

- Mapa detallado de relación entre repositorios: [`MAPA_TRAZABILIDAD_REPOSITORIOS.md`](MAPA_TRAZABILIDAD_REPOSITORIOS.md)
- Manifiesto completo de archivos migrados: [`docs-manifest.json`](docs-manifest.json)
- Validar integridad de enlaces y ausencia de secretos:

```bash
python3 scripts/validate_links.py
```
