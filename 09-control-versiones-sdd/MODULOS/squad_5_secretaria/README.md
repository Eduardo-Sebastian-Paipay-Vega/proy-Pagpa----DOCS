# Historial SDD — `squad_5_secretaria` (M11, M13)

**Responsable:** Squad 5 — Secretaría y Portal Web  
**RFs vinculados:** `RF-59`–`RF-64`, `RF-69`–`RF-71`, `RF-84`–`RF-88`

## Rutas reales conectadas
- **Frontend:** `frontend/modules/squads/squad_5_secretaria/`, `frontend/modules/landing/`, `frontend/app/(landing)/`, `frontend/app/(intranet)/intranet/libretas/`, `frontend/app/(intranet)/intranet/secretaria/`
- **Backend:** `backend/src/routes/{documents,portal}.routes.ts`
- **Base de datos:** Tablas base en `database/migrations/20261022000000_baseline_consolidado.sql`
- **Arquitectura Squad:** [`Squad 5 - Secretaria y Portal Web`](../../../03-arquitectura-y-diseno/sdd-squads/squad-5-secretaria-y-portal-web/readme.md)

## Expedientes registrados
- [`SDD-2026-003`](SDD-2026-003/SPEC.md) (2026-11-21) — Evolución Frontend-First del Verificador Criptográfico Público QR (`/verificar/[token]` y `/verificar`, `RF-60 / CU-REP-02`) con buscador manual, dictámenes `AUTENTICO` / `REVOCADO` / `NO_ENCONTRADO`, hash SHA-256 copiable y `VerifierDemoSimulator`.
- [`SDD-2026-004`](SDD-2026-004/SPEC.md) (2026-11-21) — Construcción Frontend-First de la Mesa de Partes Virtual Pública (`/tramites/consulta`, `RF-69`, `RF-86 / CU-TRA-01`) con seguimiento de expedientes (`movimientos[]` y `respuestaOficial`), registro ciudadano con Comprobante Digital y `MesaPartesDemoSimulator`.
- [`SDD-2026-005`](SDD-2026-005/SPEC.md) (2026-11-21) — Evolución de la Zona Pública (`/`, `/noticias`, `/noticias/[slug]`, `/contacto`, `RF-69`, `RF-70`, `RF-84`, `RF-85`): Cartelera Digital, Gestor de Noticias con Galería y enlace a Facebook, Calendario Cívico Interactivo y `PortalPublicDemoSimulator`.
- [`SDD-2026-012`](SDD-2026-012/SPEC.md) (2026-11-21) — Pantallas 36 y 37 (`/intranet/secretaria/{libretas,actas,cuadro-merito,mesa-partes,certificados,siagie}`, `RF-59`–`RF-64`, `RF-86`–`RF-88`): emisión sellada SHA-256, cuadro de mérito, Mesa de Partes interna, certificados en línea, exportación SIAGIE y `Squad5SecretariaDemoSimulator`.
- [`SDD-2026-015`](SDD-2026-015/SPEC.md) (2026-11-22) — Portada pública (`/`, `RF-71`) con fotos y videos reales del catálogo `docs/Photos.md`: 17 fotos WebP y 2 videos 720p en `frontend/public/campus/`; pendientes las tomas de cultura, laboratorios UNSCH, preuniversitario y el video VID-07.
- [`SDD-2026-023`](SDD-2026-023/SPEC.md) (2026-11-22) — Fase D de `/mock-free-audit`: portal público (`/`, `/noticias`, `/noticias/[slug]`, `/contacto`) y Mesa de partes (`/tramites/consulta`) sin datos de ejemplo ni expedientes inventados; atajos de demostración del verificador y el kiosco solo en el simulador (`RF-60`, `RF-69`–`RF-71`, `RF-84`–`RF-86`).
- [`SDD-2026-027`](../transversal_plataforma/SDD-2026-027/SPEC.md) (2026-11-23) — `tenant_id` + RLS en `noticias_galeria`.
- [`SDD-2026-029`](SDD-2026-029/SPEC.md) (2026-11-23) — `POST /portal/news` deja de simular la publicación en Facebook (`501 FACEBOOK_NOT_INTEGRATED`); el panel retira la opción (`RF-85`).
- [`SDD-2026-038`](SDD-2026-038/SPEC.md) (2026-11-26) — Tarjetas apiladas e inclinadas (Roja `z-30` → Amarilla `z-20` → Verde `z-10`) con descenso animado por scroll/cursor en `DeliveryThemesSection.tsx` y gráficas de barras horizontales con contadores ascendentes y remate "boom" en `StrengthsStatsSection.tsx` (`RF-71`).
- [`SDD-2026-039`](SDD-2026-039/SPEC.md) (2026-11-26) — Barra de scrolling general del landing (`LandingScrollBar.tsx` + scrollbar nativo estilizado en `globals.css`) para todas las rutas de `frontend/app/(landing)/layout.tsx` (`RF-71`).
- [`SDD-2026-040`](SDD-2026-040/SPEC.md) (2026-11-26) — Fondo ilustrado global y continuo en estilo *line-art* minimalista (`LandingAndeanPatternBackground.tsx`) sobre `bg-[#FCFBF9]` para las 7 secciones claras de la landing (`RF-71`).
- [`SDD-2026-041`](SDD-2026-041/SPEC.md) (2026-11-26) — Conversión de `Patrón Andino Peruano en Línea Fina` a WebP transparente (`patron-andino-linea-fina.webp`) e integración en bucle continuo atenuado en `LandingAndeanPatternBackground.tsx` (`RF-71`).
- [`SDD-2026-045`](SDD-2026-045/SPEC.md) (2026-11-27) — Estandarización visual y arquitectónica de las 12 subrutas públicas de `app/(landing)` (`SDD-2026-010`: `InstitutionalPageHeader`, `SectionContainer`, patrón andino global en layout y unificación de Lotes A, B y C; `RF-60`, `RF-69`–`RF-71`, `RF-84`–`RF-86`).
- [`SDD-2026-047`](SDD-2026-047/SPEC.md) (2026-11-27) — Pie del landing: tarjeta marfil `#FAF7F3` con textos borgoña, escudo compartido de la UNSCH para «Guamán Poma» (antes `GP`) y barra de créditos del Servicio Social Universitario IS-480 (2026-II).
- [`SDD-2026-049`](SDD-2026-049/SPEC.md) (2026-11-27) — Sección pública `/proyecto` y 3 sub-pestañas (`/proyecto/intranet`, `/proyecto/app-asistencias` Fase 3, `/proyecto/equipo`), `ProyectoSubNav`, integración en `Navbar.tsx` y `Footer.tsx`, SEO y `sitemap.ts` (`RF-71`).
- [`SDD-2026-048`](SDD-2026-048/SPEC.md) (2026-11-27) — Rendimiento del landing (P0): bloque de texto del hero visible desde el HTML (entrada CSS solo de desplazamiento) y `emblema-unsch.webp` de 899 KB a 20 KB.
- [`SDD-2026-050`](SDD-2026-050/SPEC.md) (2026-11-27) — Rendimiento del landing (P1): patrón andino de 791 KB a 279 KB, escudo grabado `.webp` de 607 KB a 33 KB y portadas de noticias con dimensiones y carga diferida.
- [`SDD-2026-053`](SDD-2026-053/SPEC.md) (2026-11-27) — Mockups 3D interactivos (`SafariMockup`, `SmartphoneMockup`, `Perspective3DWrapper`) en `/proyecto`, `/proyecto/intranet` y `/proyecto/app-asistencias` (`RF-71`, Ley N.° 29733).
- [`SDD-2026-054`](../transversal_plataforma/SDD-2026-054/SPEC.md) (2026-11-27) — Corrección del menú móvil en `Navbar.tsx` y `SheetContent` por portal en `document.body` (`RF-71`, `RNF-01`).
- [`SDD-2026-056`](SDD-2026-056/SPEC.md) (2026-11-27) — Rendimiento del landing (`T-06` fase 1): `LazyMotion` con `domAnimation` cargado tras la hidratación y `m.*` en los 10 componentes animados; JS inicial de `/` de 910 807 B a 828 477 B sin cambios visuales.
- [`SDD-2026-055`](SDD-2026-055/SPEC.md) (2026-11-27) — Fondo andino visible de nuevo en la portada: el contenedor de `app/(landing)/page.tsx` repetía `.bbd-page` y su fondo blanco tapaba el patrón del layout (regresión de `3170092c`).
