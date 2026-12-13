# Especificación del Cambio — `SDD-2026-045` (`SDD-2026-010` Portal Institucional)

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-045` *(referenciado en el requerimiento como `SDD-2026-010`; en `SDD_VERSIONES/` el ID `SDD-2026-010` ya estaba asignado a `squad_2_asistencia`)* |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`MINOR`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/app/(landing)/`, `frontend/modules/landing/`, `frontend/modules/squads/squad_5_secretaria/components/Public*.tsx`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-60`, `RF-69`, `RF-70`, `RF-71`, `RF-84`–`RF-86` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-27` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

Las subpáginas públicas de `frontend/app/(landing)/` presentaban divergencias visuales respecto a la página principal `/`:
- Cabeceras interiores (*Page Headers*) desproporcionadas (`hero-one`/`hero-two`/`hero-three` con `pt-36..44` y `text-6xl`).
- Fondos planos (`bg-[#FFFCF8]`) sin el patrón andino continuo `LandingAndeanPatternBackground`.
- Escalas tipográficas, radios de borde (`rounded-2xl` vs `rounded-3xl`), sombras y contenedores heterogéneos entre vistas institucionales, editoriales y los flujos transaccionales públicos (`/tramites/consulta`, `/verificar`, `/verificar/[token]`, `/verificar/credencial/[codigo]`).

---

## 3. Objetivo y Alcance

- **Objetivo:** Estandarizar visual y arquitectónicamente las 12 rutas públicas de `app/(landing)` extrayendo primitivas compartidas (`InstitutionalPageHeader`, `SectionContainer`, `SectionHeading`, `FadeUp`) y elevando el lienzo `LandingAndeanPatternBackground` a `app/(landing)/layout.tsx`, preservando al 100 % la lógica de negocio, metadatos SEO, `data-testid` y el diseño base de `/`.
- **Frontera (Out-of-Scope):** No se modifican `app/(intranet)`, `app/kiosco`, `app/(system)`, servicios (`*.service.ts`, `*.server.ts`), esquemas Zod ni contratos de backend.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Layout | `frontend/app/(landing)/layout.tsx` | Montaje global de `LandingAndeanPatternBackground` sobre `bg-[#FCFBF9]` |
| Página `/` | `frontend/app/(landing)/page.tsx` | Retiro de wrapper duplicado del patrón andino (paridad visual preservada) |
| Primitiva | `frontend/modules/landing/components/InstitutionalPageHeader.tsx` | Nuevo componente estándar de cabecera interior con breadcrumbs y badge |
| Primitiva | `frontend/modules/landing/components/SectionContainer.tsx` | Nuevos componentes `SectionContainer`, `SectionHeading` y `FadeUp` (con `useReducedMotion`) |
| Lote A | `frontend/modules/landing/views/{PorQueElegirnosView,NivelesView,ServiciosView,AdmisionView}.tsx` | Migración a cabecera compacta, tarjetas `shadcn/ui` y ritmo vertical uniforme |
| Lote B | `frontend/modules/landing/views/{NoticiasView,NoticiaDetailView,TestimoniosView,ContactoView}.tsx` | Migración editorial (`aspect-video`, lectura `max-w-3xl`, citas uniformes, grid 2 columnas) |
| Lote C | `frontend/modules/squads/squad_5_secretaria/components/{PublicMesaPartesView,PublicQrVerifierView,PublicCredentialVerifierView}.tsx` | Unificación bajo "Sello de Autenticidad Digital / Atención Ciudadana" preservando lógica y `data-testid` |
