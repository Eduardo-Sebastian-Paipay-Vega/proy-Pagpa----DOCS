# Especificación del Cambio — `SDD-2026-005`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-005` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/` y `frontend/app/(landing)/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web (Arquitecto Principal Frontend) |
| **RF / RNF / CU vinculados** | `RF-69`, `RF-70`, `RF-84`, `RF-85` / `CU-PUB-01`, `CU-PUB-02`, `CU-PUB-04`, `CU-PUB-05` |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-21` |
| **Estado** | `Registrado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad (Por qué se modifica)

1. El portal público (`/`, `/noticias`, `/contacto`) utilizaba arreglos estáticos locales desconectados del endpoint público `GET /api/v1/public/portal/:codigoModular` (`backend/src/routes/portal.routes.ts`).
2. Faltaba la ruta dinámica de detalle de noticia con galería de imágenes y enlace a la publicación oficial de Facebook (`/noticias/[slug]` — `RF-84`, `RF-85`).
3. En `/contacto` faltaba el bloque interactivo de **Calendario Cívico y Escolar (`RF-70`)** filtrable por mes y por nivel educativo (`Inicial`, `Primaria`, `Secundaria`).
4. En `frontend/modules/landing/components/Home.tsx` existían 3 warnings de ESLint por imports no utilizados (`Award`, `BookOpen`, `ShieldCheck`).

---

## 3. Objetivo y Alcance (Qué cambiará)

- **Objetivo:** Conectar la Cartelera Digital (`RF-69`), el Gestor de Noticias con Galería y Facebook (`RF-84`, `RF-85`) y el Calendario Cívico Escolar (`RF-70`) bajo arquitectura Frontend-First con contrato dual (`API Real` hacia `GET /api/v1/public/portal/:codigoModular` + fallback resiliente a `portal-public.mock.ts`), respetando estrictamente `landing-design-guardian`.
- **Dentro del alcance:**
  - `frontend/modules/landing/types/portal-public.types.ts`: Contratos `ComunicadoPublico`, `NoticiaPublica`, `EventoCivicoEscolar` y DTO de `/public/portal/:codigoModular`.
  - `frontend/modules/landing/mocks/portal-public.mock.ts`: Comunicados oficiales UNSCH, noticias con `slug` y galería usando assets reales de `frontend/public/` (`/hero-pabellon.webp`, `/emblema-unsch-grabado.webp`, `/emblema-unsch.webp`), y calendario cívico escolar de Ayacucho / UNSCH.
  - `frontend/modules/landing/services/portal-public.service.ts`: Servicio adaptador dual con `publicGet('/public/portal/0425892')` y fallback silencioso garantizado.
  - `frontend/modules/landing/components/PortalPublicDemoSimulator.tsx`: Barra flotante QA en `NODE_ENV === 'development'`.
  - `frontend/modules/landing/components/CarteleraDigitalSection.tsx`: Sección de Cartelera Digital (`RF-69`) integrada en `/` (`frontend/app/(landing)/page.tsx` y `Home.tsx`) con filtro por categoría y modal de lectura completa.
  - `frontend/app/(landing)/noticias/page.tsx` y nueva ruta `frontend/app/(landing)/noticias/[slug]/page.tsx`: Listado filtrable y vista de detalle con galería de fotos y enlace al feed oficial de Facebook.
  - `frontend/app/(landing)/contacto/page.tsx`: Integración del Calendario Cívico y Escolar Interactivo (`RF-70`).
  - Limpieza de los 3 imports no utilizados en `frontend/modules/landing/components/Home.tsx`.
- **Fuera del alcance:**
  - No se modifica `Navbar.tsx`, `Footer.tsx` ni las 7 secciones estéticas base del landing (`HeroSection` a `StrengthsStatsSection`).

---

## 4. Archivos Reales Afectados (Identificados en Paso 1)

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Landing Types) | `frontend/modules/landing/types/portal-public.types.ts` | Crear |
| Frontend (Landing Mocks) | `frontend/modules/landing/mocks/portal-public.mock.ts` | Crear |
| Frontend (Landing Services) | `frontend/modules/landing/services/portal-public.service.ts` | Crear |
| Frontend (Landing Components) | `frontend/modules/landing/components/PortalPublicDemoSimulator.tsx` | Crear |
| Frontend (Landing Components) | `frontend/modules/landing/components/CarteleraDigitalSection.tsx` | Crear |
| Frontend (Landing Components) | `frontend/modules/landing/components/Home.tsx` | Modificar (limpiar 3 imports no usados + conectar cartelera) |
| Frontend (Rutas Landing) | `frontend/app/(landing)/page.tsx` | Modificar (integrar `CarteleraDigitalSection`) |
| Frontend (Rutas Landing) | `frontend/app/(landing)/noticias/page.tsx` | Modificar |
| Frontend (Rutas Landing) | `frontend/app/(landing)/noticias/[slug]/page.tsx` | Crear |
| Frontend (Rutas Landing) | `frontend/app/(landing)/contacto/page.tsx` | Modificar (añadir Calendario Cívico y Escolar `RF-70`) |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Protección `landing-design-guardian`):** Se conservan intactas las clases `.bbd-*`, `Navbar`, `Footer` y las secciones existentes de `/`.
2. **CA-02 (Cartelera Digital `RF-69` en `/`):** Filtro por categoría (`COMUNICADO`, `ADMISION`, `ACADEMICO`, `URGENTE`) y modal de detalle completo sin salir de `/`.
3. **CA-03 (Noticias y Galería `RF-84` / `RF-85`):** `/noticias` con buscador y filtro + nueva ruta `/noticias/[slug]` con galería de imágenes institucionales y botón *"Ver publicación en Facebook oficial"*.
4. **CA-04 (Calendario Cívico Escolar `RF-70` en `/contacto`):** Bloque interactivo filtrable por mes y por nivel educativo (`TODOS`, `INICIAL`, `PRIMARIA`, `SECUNDARIA`).
5. **CA-05 (Calidad Técnica):** `Home.tsx` con **0 warnings** de ESLint; `npx tsc --noEmit` y `npm run lint` en `frontend/` con **0 errores**.
