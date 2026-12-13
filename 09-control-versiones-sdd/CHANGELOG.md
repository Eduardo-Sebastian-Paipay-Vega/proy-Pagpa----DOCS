# Historial de Cambios del Proyecto (CHANGELOG.md)

Formato basado en *Keep a Changelog* y Versionado Semántico, integrado con los identificadores `SDD-YYYY-NNN` de `SDD_VERSIONES/`.

> [!NOTE]
> Este archivo es **acumulativo y solo de adición cronológica**. No se eliminan ni reescriben versiones o registros anteriores.

---

## [Sin liberar / Unreleased] — Línea de desarrollo activa

### Agregado (`SDD-2026-057` / Ref. `SDD-2026-053` — 2026-11-27)
- **Integración Operativa Docente – Cursos – Salones – Horarios – Portal Web – Media Storage (`RF-07`, `RF-17`, `RF-18`, `RF-32`–`RF-36`, `RF-38`, `RF-71`):**
  - Migración PostgreSQL `20261127000300_horarios_plana_docente_storage.sql` + D1 (`bloques_horarios`, `horarios_clase` con anti-conflictos `uq_horarios_seccion_slot` y `uq_horarios_docente_slot`, `perfiles_docentes`, `archivos_media`, RLS `AS RESTRICTIVE`).
  - Backend Dual Express + Cloudflare Worker: CRUD completo de cursos/competencias y carga lectiva N:M (`/curriculum/*`), motor de horarios sin cruces `409 SCHEDULE_CONFLICT` y publicación web (`/schedules/*`), jornada docente y planilla horaria pedagógica sin cálculo salarial (`/attendance/teacher-shifts`), perfil público de plana docente (`/users/:id/teacher-profile`, `/public/teachers`), horarios públicos (`/public/schedules`) y subida centralizada de imágenes PNG/JPG/WebP ≤ 3 MB (`/media/upload`, `/public/media/*`).
  - Frontend Intranet + Portal: `/intranet/administracion/cursos`, `/intranet/horarios`, `JornadaDocentePanel.tsx` (Planilla Horaria CSV), filtro automático de cursos por salón/carga en Squad 3, `ImageUploadDropzone` + `AvatarImage` en Perfil/Usuarios/Portal, y vistas públicas `/institucional/horarios` y `/institucional/plana-docente`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-057/`](MODULOS/transversal_plataforma/SDD-2026-057/SPEC.md) · [`docs/AUDITORIA_HORARIOS_CURSOS_MEDIA_2026-11-27.md`](../08-ejecucion-sprints-y-auditorias/auditorias-tecnicas/auditoria-horarios-cursos-media-2026-11-27.md).

### Corregido (`SDD-2026-054` — 2026-11-27)
- **Menú móvil del portal público y portal de `SheetContent` (`RF-71`, `RNF-01`):**
  - `frontend/components/ui/sheet.tsx`: `SheetContent` ahora se renderiza en `document.body` vía `createPortal` (evitando el *containing block* de `backdrop-blur-*` en `Navbar.tsx`), bloquea/restaura el scroll de `body`, gestiona el foco inicial y de retorno, y valida el último `[role="dialog"]` al cerrar con `Escape`; `SheetHeader` incorpora `shrink-0`.
  - `frontend/modules/landing/components/Navbar.tsx`: cierre automático del drawer al cambiar de ruta, ajustes `< sm` para `360 px` (`gap-2`, `px-3`, `min-w-0`, botón `Admisión 2027` y trigger con `shrink-0`), `pr-12` en `SheetHeader`, `min-h-0 overscroll-contain` y `focus-visible:ring-white/60` en enlaces del drawer.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-054/`](MODULOS/transversal_plataforma/SDD-2026-054/SPEC.md).

### Corregido (`SDD-2026-055` — 2026-11-27)
- **Fondo andino visible de nuevo en la portada (`RF-71`):** el contenedor de `app/(landing)/page.tsx` repetía `.bbd-page`, cuya regla en `globals.css` le daba fondo blanco opaco y tapaba el patrón del layout público desde `3170092c` (`SDD-2026-045`). Se quita la clase redundante; el `.bbd-page` del layout se conserva.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-055/`](MODULOS/squad_5_secretaria/SDD-2026-055/SPEC.md).

### Rendimiento (`SDD-2026-056` — 2026-11-27)
- **`framer-motion` con carga diferida en el landing (`RF-71`, `T-06` fase 1 de `docs/optimizacion/BLUEPRINT_F5.md`):** el layout público usa `LazyMotion` (`strict`) con `domAnimation` cargado por `import()` y los 10 componentes animados pasan de `motion.*` a `m.*`. JS cargado de inicio en `/` (build de vinext local): 910 807 → 828 477 B (−22 KB en Brotli); First Load JS de `next build`: 210 → 184 kB. Animaciones sin cambios (capturas idénticas a la base).
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-056/`](MODULOS/squad_5_secretaria/SDD-2026-056/SPEC.md).

### Seguridad, Privacidad y Performance (`SDD-2026-052` — 2026-11-27)

- **RLS `AS RESTRICTIVE` en PostgreSQL 16 + Paridad Worker/D1 (`database/migrations/20261127000200_rls_privacidad_docente_indices.sql`):** Políticas restrictivas por operación (`SELECT`/`INSERT`/`UPDATE`/`DELETE`) sobre 12 tablas sensibles (`grados_secciones`, `carga_lectiva`, `matriculas`, `asistencias_alumnos`, `evaluaciones`, `calificaciones`, `conclusiones_descriptivas`, `actividades_evaluativas`, `apoderados_estudiantes`, `carnes_escolares`, `documentos_emitidos`, `solicitudes_certificado`) usando `app.current_tenant_id`, `app.current_persona_id` y `app.current_active_role`, más 9 índices compuestos y regeneración D1 (`88` índices).
- **Propagación transaccional + `privacy-scope` dual:** `AsyncLocalStorage<RlsSessionContext>` en `backend/src/config/database.ts` + `auth.middleware.ts`; `privacy-scope.ts` simétrico en Express y Worker para aislar docentes (`tutor_id` / `carga_lectiva`), apoderados (vínculo + consentimiento Ley N.° 29733) y alumnos (datos propios); `TenantCacheService` segmentado por docente; enlace Salón–Maestro (`RF-07`) en `/school/sections` y `SchoolConfigPanel.tsx`.
- **Verificación Zero-Leakage, `EXPLAIN ANALYZE` y E2E:** Suite `database/tests/privacidad-rls-aislamiento.test.mjs` (`6/6` en verde, planes `Index Scan`/`Bitmap Index Scan` `< 1 ms`), Playwright Chromium `frontend/e2e/privacidad-4-visiones.spec.mjs` (`1/1` en verde) y reporte `docs/AUDITORIA_PRIVACIDAD_RLS_PERFORMANCE_2026-11-27.md`.

### Agregado (`SDD-2026-053` — 2026-11-27)
- **Mockups 3D interactivos en `/proyecto` (`RF-71`, Ley N.° 29733):**
  - Nuevo componente `DeviceMockups.tsx` (`Perspective3DWrapper`, `SafariMockup` con `Dialog` de ampliación, `SmartphoneMockup` etiquetado `Fase 3 · Concepto` y vistas esquemáticas anonimizadas) usando `m.*` de `framer-motion` compatible con `LazyMotion strict`.
  - Integrado en `/proyecto` (composición dual), `/proyecto/intranet` (selector de 4 pantallas clave) y `/proyecto/app-asistencias` (flujo proyectado en 3 pasos), preparado para recibir capturas reales `.webp` en `public/proyecto/`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-053/`](MODULOS/squad_5_secretaria/SDD-2026-053/SPEC.md).

### Cambiado (`SDD-2026-051` — 2026-11-27)
- **Auditoría funcional en loop de las 50 rutas y 4 visiones (Ref. `SDD-2026-034`, `H-01`–`H-07`):**
  - Migración aditiva [`20261127000100_s1_s2_rbac_y_ficha_apoderado.sql`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/database/migrations/20261127000100_s1_s2_rbac_y_ficha_apoderado.sql) y paridad D1 (`provision-institution.ts`) completando `rol_permisos_core` y añadiendo `fn_registrar_ficha_apoderado` (`SECURITY DEFINER`).
  - Propagación de `personaId`, `rolePermissions` y `X-Active-Role` en Express, Cloudflare Worker y `SessionProvider.tsx`, más validación estricta `roleAllowed && hasPermission` en `navigation.config.ts` (`H-07`).
  - Selector táctil de Nivel Educativo (`Inicial`, `Primaria`, `Secundaria`) en `/activar-apoderado` (`SelfServiceView.tsx`), RLS aplicativo para `APODERADO` y `ESTUDIANTE` (`GET /academics/enrollments/me`, `/attendance/records`, `/credentials`, `/analytics/appointments`, `/documents`) y solicitud de justificación 48 h (`POST /attendance/:id/request-justification`).
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-051/`](MODULOS/transversal_plataforma/SDD-2026-051/SPEC.md) · [`docs/AUDITORIA_FUNCIONAL_LOOP_2026-11-27.md`](../08-ejecucion-sprints-y-auditorias/auditorias-tecnicas/auditoria-funcional-loop-2026-11-27.md).

### Agregado (`SDD-2026-049` — 2026-11-27)
- **Sección pública «Proyecto Digital IS-480» (`/proyecto` y 3 sub-pestañas, `RF-71`):**
  - Nuevas rutas estáticas públicas `/proyecto` (Visión General), `/proyecto/intranet` (Desarrollo de la Intranet M1–M13), `/proyecto/app-asistencias` (Hoja de Ruta Fase 3 Post-Piloto) y `/proyecto/equipo` (los 5 Squads EPIS–UNSCH del SSU IS-480), con navegación secundaria compartida (`ProyectoSubNav.tsx`), metadatos SEO únicos y JSON-LD `BreadcrumbList`.
  - Integración en `Navbar.tsx` (menú desplegable `Proyecto` en escritorio con enlaces reales `<Link>` y grupo en `Sheet` móvil) y en `Footer.tsx` (enlace rápido y enlace en barra de créditos IS-480).
  - Registro en `sitemap.ts`, `tests/seo/seo.test.mjs`, `.claude/landing-design/scope.json` y `docs/arquitectura/routes-map.json`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-049/`](MODULOS/squad_5_secretaria/SDD-2026-049/SPEC.md).

### Rendimiento (`SDD-2026-050` — 2026-11-27)
- **Activos del landing más ligeros (`RF-71`, P1 de `docs/optimizacion/BLUEPRINT_F5.md`):** patrón andino de 791 KB a 279 KB (1254 px; el mosaico mantiene su tamaño visible), escudo grabado `.webp` de 607 KB a 33 KB, y portadas de noticias con dimensiones y carga diferida.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-050/`](MODULOS/squad_5_secretaria/SDD-2026-050/SPEC.md).

### Rendimiento (`SDD-2026-048` — 2026-11-27)
- **Hero del landing visible desde el HTML y emblema ligero (`RF-71`, P0 del blueprint `docs/optimizacion/BLUEPRINT_F5.md`):** la entrada del bloque de texto del hero pasa de `framer-motion` con `opacity:0` a una animación CSS solo de desplazamiento (`motion-safe:`); `emblema-unsch.webp` baja de 899 KB a 20 KB. LCP de laboratorio móvil local: 7 106–8 186 ms → 1 506–2 419 ms.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-048/`](MODULOS/squad_5_secretaria/SDD-2026-048/SPEC.md).

### Cambiado (`SDD-2026-045` — 2026-11-27)
- **Estandarización visual y arquitectónica de `app/(landing)` (`SDD-2026-010`, `RF-60`, `RF-69`–`RF-71`, `RF-84`–`RF-86`):**
  - Extracción de primitivas compartidas en `frontend/modules/landing/components/`: `InstitutionalPageHeader.tsx` (cabecera interior compacta con breadcrumbs y badge `#6B1D2F`) y `SectionContainer.tsx` (`SectionContainer`, `SectionHeading` y `FadeUp` con `useReducedMotion`).
  - Centralización de `<LandingAndeanPatternBackground />` en `frontend/app/(landing)/layout.tsx` sobre `bg-[#FCFBF9]`, manteniendo `/` (`app/(landing)/page.tsx`) sin cambios visuales.
  - Migración por lotes (A: `/por-que-elegirnos`, `/niveles`, `/servicios`, `/admision`; B: `/noticias`, `/noticias/[slug]`, `/testimonios`, `/contacto`; C: `/tramites/consulta`, `/verificar`, `/verificar/[token]`, `/verificar/credencial/[codigo]`) preservando lógica, metadatos SEO, `TurnstileField`, validación Zod y todos los `data-testid`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-045/`](MODULOS/squad_5_secretaria/SDD-2026-045/SPEC.md).

### Cambiado (`SDD-2026-047` — 2026-11-27)
- **Pie del landing (`RF-71`):** tarjeta de contacto en marfil institucional `#FAF7F3` con textos borgoña (antes rosa `#F9A7B1`), marca «Guamán Poma» con el escudo compartido de la UNSCH (antes `GP`) y barra de créditos «Desarrollado por estudiantes de Ingeniería de Sistemas de la UNSCH · Servicio Social Universitario IS-480 (2026-II)».
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-047/`](MODULOS/squad_5_secretaria/SDD-2026-047/SPEC.md).

### Seguridad y accesibilidad (`SDD-2026-046` — 2026-11-27)
- **Pendientes de la auditoría SEO (`RF-71`; hallazgos SEO-SEC-003, SEO-A11Y-001, SEO-ICON-001):**
  - CSP sin los orígenes de Google Fonts, que ya no se usan (Worker y `_headers`).
  - Pie del landing: glifo `in` en SVG y nombre accesible del destino real; Lighthouse sin `label-content-name-mismatch`.
  - `favicon.ico` (antes 404 en producción), `apple-touch-icon.png` e iconos 192/512 cuadrados (escudo blanco sobre `#6B1D2F`), con pruebas en `tests/seo/`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-046/`](MODULOS/transversal_plataforma/SDD-2026-046/SPEC.md).

### Rendimiento y QA (`SDD-2026-044` — 2026-11-27)
- **Fase 3 SEO del portal público (`RF-71`; hallazgos SEO-CWV-001, SEO-QA-001, SEO-CORE-001):**
  - Roboto y Roboto Condensed autoalojadas con `next/font` (variables); se retira la hoja de Google Fonts que bloqueaba el render. Sin cambio visual.
  - Suite `tests/seo/` (12 pruebas `node:test`, sin dependencias) y paso en el job `frontend` de CI.
  - `docs/seo/seo-config.json` (valores reales) y `docs/arquitectura/routes-map.json` (extraído del código); `busqueda auditar --strict` sin errores (89/100).
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-044/`](MODULOS/transversal_plataforma/SDD-2026-044/SPEC.md).

### Agregado (`SDD-2026-043` — 2026-11-27)
- **Fase 2 SEO técnico del portal público (`RF-71`, `RF-84`, `RF-85`; hallazgos SEO-TEC-001..004, SEO-FE-001, SEO-BE-001, SEO-SD-001, SEO-OG-001, SEO-INF-001):**
  - Título, descripción, canonical (`https://pagpa.org`), Open Graph y Twitter únicos por página pública; las 8 páginas `'use client'` pasan a vistas en `frontend/modules/landing/views/` con `page.tsx` de servidor.
  - `app/robots.ts`, `app/sitemap.ts` (dinámico, incluye noticias), `app/manifest.ts`; JSON-LD `EducationalOrganization`, `NewsArticle` y `BreadcrumbList`.
  - Noticias renderizadas en servidor (binding `API` vía `cloudflare:workers`) con 404 real para slugs inexistentes; 301 `www.` → apex en el Worker.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-043/`](MODULOS/transversal_plataforma/SDD-2026-043/SPEC.md).

### Seguridad (`SDD-2026-042` — 2026-11-27)
- **No indexación de rutas privadas y del verificador público (Fase 1 auditoría SEO `/busqueda`, hallazgos SEO-SEC-001/002; `RF-60`, `RF-71`, Ley N.° 29733):**
  - Fuente única [`frontend/lib/seo/indexing-rules.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/lib/seo/indexing-rules.ts) y constantes [`noindex-metadata.ts`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/lib/seo/noindex-metadata.ts).
  - `robots: noindex, nofollow` en el layout `(intranet)` (intranet, activación y recuperación), `/kiosco` y nuevos layouts `verificar/` y `tramites/` (más `referrer: no-referrer`); `/login` en `noindex, follow`.
  - Worker `sms-web`: `X-Robots-Tag` en prefijos privados y `/api/v1/*` también en producción; `Referrer-Policy: no-referrer` en rutas con token.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-042/`](MODULOS/transversal_plataforma/SDD-2026-042/SPEC.md).

### Agregado (`SDD-2026-041` — 2026-11-26)
- **Patrón andino en WebP transparente y bucle continuo para el fondo de la landing (`RF-71`):**
  - Conversión de `Patrón Andino Peruano en Línea Fina.png` a [`patron-andino-linea-fina.webp`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/public/patron-andino-linea-fina.webp) (`1672×941`, canal alfa transparente sin fondo sólido y bordes suavizados para mosaico continuo).
  - Actualización de [`LandingAndeanPatternBackground.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/landing/components/LandingAndeanPatternBackground.tsx) con `bg-repeat` y escala fluida `clamp(480px, 55vw, 860px) auto`, opacidad elevada (`opacity-[0.20] md:opacity-[0.24]`), saturación suave (`saturate-[0.88]`), velo editorial central (`0.16`) y retiro de las líneas divisorias `border-neutral-200/80` entre las 7 secciones claras sin alterar contenido, navbar ni footer.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-041/`](MODULOS/squad_5_secretaria/SDD-2026-041/SPEC.md).

### Agregado (`SDD-2026-040` — 2026-11-26)
- **Fondo ilustrado global y continuo en estilo *line-art* minimalista (`RF-71` — secciones claras de la landing):**
  - Nuevo componente [`LandingAndeanPatternBackground.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/modules/landing/components/LandingAndeanPatternBackground.tsx) montado en [`frontend/app/(landing)/page.tsx`](https://github.com/Eduardo-Sebastian-Paipay-Vega/school-management-system/blob/dev/frontend/app/%28landing%29/page.tsx) sobre `bg-[#FCFBF9]` recorriendo de forma continua las 7 secciones claras bajo el Hero (`bg-transparent` dentro de `relative z-10`, preservando `lg:sticky` en `DeliveryThemesSection.tsx`), sin modificar textos, botones, tarjetas, navbar ni footer.
  - Trazos *line-art* bicolor (`#6B1426` y `#B89352`/`#C5A467`) en márgenes laterales (`opacity-[0.10]` / `md:opacity-[0.16]`–`[0.18]`) con 2 guardas textiles laterales, 7 bandas pareadas (Sol Inti, halcones/cóndores, llamas en andenes, cantuta/retama, arquería de Huamanga, retablo ayacuchano, Chakana, crónica de Guamán Poma, antorcha/compás, estudiantes leyendo y cosecha andina) y parallax sutil por scroll (`framer-motion` con `useReducedMotion`).
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-040/`](MODULOS/squad_5_secretaria/SDD-2026-040/SPEC.md).

### Agregado (`SDD-2026-039` — 2026-11-26)
- **Refactorización visual UI/UX, ritmo editorial, unificación cromática `#6B1D2F` y barra de scrolling flotante (`RF-71`):**
  - `Navbar.tsx`: encabezado compacto (`h-14 sm:h-16`) con detección de scroll (`scrollY > 40`) que transiciona suavemente de barra flotante (`top-4 max-w-7xl rounded-xl`) a barra fija de ancho completo (`top-0 max-w-full rounded-none bg-[#6B1D2F]/98`), escudo con fondo transparente, 6 enlaces centrales, `Intranet` en `Button variant="ghost"`, CTA `Admisión 2027` blanco sólido y `Sheet` móvil.
  - `HeroSection.tsx`: overlay vertical WCAG AA (`from-black/75 via-black/55 to-black/85`), badges *glassmorphism*, `H1` proporcional (`text-3xl sm:text-5xl lg:text-6xl font-extrabold tracking-tight`), grupo de CTAs centrales e indicador de scroll `bottom-6`.
  - `BentoSection.tsx`: reemplazo de cajas rosa pastel y rojo ladrillo por una sección editorial dividida (`bg-[#FAFAF9]`, 7 columnas con la cita del Mg. Yecid Ramírez Chipana + 5 columnas con la tarjeta única `"El plan para el futuro de Guamán Poma"` en `#6B1D2F` y vista previa documental `FileText`).
  - `AmbitionSection.tsx`: columna izquierda con `Badge` (`bg-[#6B1D2F]/10`), fila limpia de 3 indicadores institucionales (`62 Años`, `3 Niveles`, `100%`) reemplazando las 4 píldoras clicables y 2 CTAs principales con micro-interacciones; columna derecha con **Grid 2x2 simétrico** (`h-56 sm:h-60`), degradado WCAG AA (`from-black/90 via-black/45 to-black/10`), badges *glass* en `bg-[#6B1D2F]/90` y *Staggered Reveal* (`whileInView`).
  - `FocusDriversSection.tsx`, `GameChangersSection.tsx`, `DeliveryThemesSection.tsx`, `StrengthsStatsSection.tsx` y `CarteleraDigitalSection.tsx`: alternancia de fondos `#FFFFFF` y `#FAFAF9`, eliminación de fondos pastel saturados, unificación del token `#6B1D2F` y uso de `Card`, `Badge` y `Button` de `shadcn/ui`.
  - `LandingScrollBar.tsx`: barrita flotante derecha sin riel de fondo, en color puro `#6B1D2F` y con arrastre real 1:1 (`setPointerCapture`) en todas las rutas bajo `(landing)/layout.tsx`.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-039/`](MODULOS/squad_5_secretaria/SDD-2026-039/SPEC.md).

### Cambiado (`SDD-2026-038` — 2026-11-26)
- **Portal público (`/`, `RF-71` — Ejes de Ejecución y Áreas Prioritarias):**
  - `DeliveryThemesSection.tsx`: las 3 tarjetas (`PERSONAS` roja `#C32942`, `EXCELENCIA` amarilla/ámbar `#ED7B32` y `ENTORNO` verde `#287548`) adoptan formato compacto de tarjetas inclinadas ("chuecas") apiladas una sobre otra (Roja arriba `z-30`, Amarilla en medio `z-20` debajo de la roja y Verde abajo `z-10` debajo de la amarilla), que se deslizan suavemente hacia abajo al hacer scroll (escritorio y móvil táctil) o al pasar el cursor (`useScroll` + `useSpring`).
  - `StrengthsStatsSection.tsx`: cada gráfica de *Áreas prioritarias / Nuestras Fortalezas* (*Impulsando la base académica y científica*, *Potenciando nuestros sectores de innovación y cultura*, *Sectores de oportunidad y proyección*) anima sus barras horizontales desde `0` hasta su tope porcentual y hace subir sus indicadores numéricos desde `0` hasta su tope numeral (`tabular-nums`) con un pulso elástico ("boom") al alcanzar el valor máximo.
  - **Expediente:** [`SDD_VERSIONES/MODULOS/squad_5_secretaria/SDD-2026-038/`](MODULOS/squad_5_secretaria/SDD-2026-038/SPEC.md).

### Corregido y verificado (`SDD-2026-037` — 2026-11-26)
- **RF-80:** la firma HMAC de plantillas Excel exige `DOCUMENT_HMAC_KEY` válida y ya no usa una clave pública de reserva.
- **RF-46:** el motor CNEB del backend rechaza notas no finitas o fuera de 0–20.
- **Auditoría:** pruebas versionadas en `tests/auditoria/`, copia independiente hermana `PROYECTO_TESTS/` y documentación `DOCUMENTACION_AUDITORIA/` incluidas en el ZIP local; 14/14 pruebas externas, backend 18/18, base 36/36, M8 compilado 16/16 y Playwright 8/8. Integración Core A/B con PostgreSQL/Redis queda sin ejecución local.
- **Integración en dev:** el Worker aplica las mismas validaciones; se amplió `database/tests/worker-parity-suite.test.mjs` y se corrigió la ejecución de dos suites D1 en Windows. Backend 23/23, base 74/74 y auditoría 14/14 en la rama de integración.
- **Expediente:** [`SDD_VERSIONES/MODULOS/squad_3_calificaciones/SDD-2026-037/`](MODULOS/squad_3_calificaciones/SDD-2026-037/SPEC.md).

### En curso (`SDD-2026-036` — 2026-11-23, rama `cloudflare`)
- **Aislamiento real de Staging (`env.staging`) y despliegue automático CI/CD (2026-11-25):** aprovisionados recursos exclusivos de staging (`sms-core-staging`, `sms-audit-staging`, `CACHE_staging`, R2/Queues/Workflows/Turnstile `0x4AAAAAAGR4WeB-5VBFevKI` y 6 secretos independientes); separados `sms-api-staging` + `sms-web-staging` (`https://staging.pagpa.org`, `X-Robots-Tag: noindex, nofollow`) de producción (`https://pagpa.org`, `https://www.pagpa.org`); añadido `.github/workflows/deploy-cloudflare.yml` (`dev` → staging, `main` → oficial tras pasar `verify`).
- **Corte a staging (E6) y producción en `https://pagpa.org` (Etapa 7, 2026-11-24):** creados widget Turnstile (`0x4AAAAAAGRkhY3XNj3Bk5sS`), subdominio Email Sending `notify.pagpa.org` + Email Routing (`contacto@`, `mesadepartes@pagpa.org`), WAF Custom + Rate Limiting en `pagpa.org`, y Zero Trust Access (`pagpa-unsch.cloudflareaccess.com`) para `/api/v1/ops/*`; cargados los 6 secretos de `sms-api` por `stdin` sin exposición; migrados datos reales PostgreSQL → D1 (`384` filas, `69/69` tablas idénticas, modo `--rls-via-supabase`, bookmarks Time Travel post-carga registrados); desplegados y verificados `sms-api` (`7603d643-...`) y `sms-web` (`79163769-...`) en `staging.pagpa.org` y `pagpa.org` / `www.pagpa.org`; actualizado `toolkit.config.json` (`cloud.provider: "cloudflare"`, `databases: ["Cloudflare D1"]`). Inicia observación de 7 días antes de retirar el stack anterior.
- **Migración de plataforma a Cloudflare (Etapas 1, 2 y 3a del Plan Maestro):** recursos D1 (`sms-core`, `sms-audit`), KV, R2 y Queues creados para `pagpa.org`; esquema D1 generado automáticamente desde las migraciones PostgreSQL reales (68 + 3 tablas, catálogos de roles/permisos) y aplicado en local y remoto; Worker `sms-api` (Hono) con salud de bindings, guardián multi-tenant `TenantDb` que reemplaza RLS, alta de institución portada desde PL/pgSQL (paridad 76/76 permisos) y Durable Objects `AuthGuard`/`NotificationHub`. Sin despliegue ni datos reales; el sistema actual no cambia.
- **Etapa 3b — autenticación y auditoría en el Worker:** router `/api/v1/auth` completo (login por usuario/correo/DNI, refresh con rotación y detección de reutilización, logout, `/me`, activación, recuperación) con JWT intercambiables con Express y bcrypt compatible con pgcrypto; middlewares `authenticateJwt`/`requireRoles`/`requirePermission`; cadena de auditoría por tenant con paridad exacta frente a `fn_auditoria_contenido` (7/7) y serialización por índice único. Corregido `logs_auditoria` en D1 (id sin autoincremento; migraciones `audit/0003` y `0004`). E2E local 33/33. El envío de correos sigue pendiente de Email Sending; sin despliegue.
- **Etapa 3b — routers `/audit`, `/school` y `/users` en el Worker:** auditoría atómica mediante outbox transaccional en `sms-core` con volcado diferido y Cron por minuto (`core/0005`); invariantes concurrentes con guardas en batch (409 `CONCURRENT_UPDATE`); importación de usuarios por CSV en bloques (XLSX no disponible en el Worker); exportación PDF con pdf-lib; trigger de validación de escalas. Esquema de importación compartido con Express (`user-import.schema.ts`). E2E local 61/61; paridad AES/HMAC con Express en ambos sentidos. `0005` aplicada en local y remoto; sin desplegar.
- **Etapa 3b — routers `/notifications` y `/guardians` en el Worker:** bandeja, preferencias y envío de avisos con difusión en vivo por WebSocket a través del Durable Object `NotificationHub`; flujo completo de apoderados (vínculo solo con ficha verificada, invitación de un solo uso, activación con consentimiento versionado, revocaciones que cierran sesión y retiran el rol). E2E local 92/92. Correos de avisos e invitaciones pendientes de Email Sending; texto oficial de consentimiento pendiente; sin desplegar.
- **Etapa 3b — routers `/academics` y `/curriculum` en el Worker:** matrícula con aforo atómico (guarda en batch) y carné QR con código de verificación calculado en el Worker; retiro, traslado y cambio de sección (ahora también respetan el aforo); importación SIAGIE todo o nada; catálogo CNEB, plan de estudios, carga lectiva, actividades evaluativas, plazos y alertas docentes con aviso. E2E local 142/142. Sin desplegar.
- **Etapa 3b — router `/attendance` y descarga `/files` en el Worker:** kiosco de portería para estudiantes, personal y practicantes; rotación de carné; sincronización offline idempotente sin el DO `KioskGate`; avisos al apoderado sin duplicados; justificación con rectificación; horas de practicantes; fotos privadas desde R2 con enlaces firmados. E2E local 176/176. Fotos de Supabase pendientes de migrar; sin desplegar.
- **Etapa 3b — router `/grades` en el Worker:** planilla Modo Excel, guardado en lote con bloqueo optimista atómico, publicación, periodos, conclusiones CNEB e importación Excel firmada (firma compatible con Express). Apoderados y estudiantes ven solo a su estudiante; la importación ya no escribe en evaluaciones cerradas. E2E local 201/201. Banco CNEB pendiente de sembrar en D1; sin desplegar.
- **Etapa 3b — router `/analytics` en el Worker:** mapas de calor, cuadro de mérito, riesgo de deserción, cumplimiento docente, Ficha 360°, métricas SSU y agenda de citas. Cada consulta queda acotada al plantel; el apoderado solo ve y gestiona sus propias citas. E2E local 223/223; sin desplegar.
- **Etapa 3b — routers `/documents` y `/credentials` en el Worker:** emisión de documentos oficiales con huella compatible con Express, solicitudes de certificados con estados finales; centro de credenciales EST/ADM/PRA con emisión, reemisión y revocación atómicas y fotos en R2 privado (sustituye Supabase Storage). E2E local 251/251; solo falta portar `/portal`; sin desplegar.
- **Etapa 3b completa — routers `/portal` y `/public` en el Worker:** verificadores públicos de documentos y credenciales, portal web, Mesa de Partes con correlativo atómico y movimientos en `sms-audit` mediante la bandeja de salida, cartelera, noticias y exportación SIAGIE. Borradores visibles solo para el equipo editor; la exportación de notas ya no mezcla periodos. Los 15 routers de Express quedan portados. E2E local 265/265; sin desplegar.
- **Etapa 4 — frontend en Workers (`sms-web` con `vinext`, 2026-11-24):** compatibilidad `vinext check` (98 %), build multi-entorno (`build:vinext`) con optimizador de imágenes (`imagesOptimizer` + binding `IMAGES`) en convivencia con `next build` (72/72); Worker `sms-web` con proxy `/api/v1/*` y WebSocket mismo-origen (`SessionProvider.tsx`) por Service Binding `API` hacia `sms-api`; `frontend/public/_headers` + HSTS + `Content-Security-Policy-Report-Only`; beacon de Cloudflare Web Analytics exclusivo en `(landing)` (Ley 29733). E2E local `worker-web-e2e.mjs` **10/10** sobre `sms-web` + `sms-api`. Turnstile (tarea 4.6) pendiente de widget/credenciales; sin desplegar.
- **Cierre de endurecimiento, BD y aislamiento D1 (2026-11-24):** regla de ciclo de vida de 7 días en R2 `sms-private` (`imports/`); zona `pagpa.org` endurecida (`ssl=strict`, `always_use_https=on`, `min_tls_version=1.2`, HSTS `31536000`, `early_hints=on`, `hotlink_protection=on`, `speed_brain=on`); límite por IP anonimizada con `AuthGuard` en rutas públicas (`/mesa-partes/submit`, `/mesa-partes/track`, `/verify`, `/credentials`, E2E `worker-web-e2e.mjs` **11/11**); diccionario BD actualizado (`DB-0002`, `0` drift); suite de aislamiento multi-tenant D1 al 100 % (`database/tests/d1-tenant-isolation.test.mjs`, **56/56** en `database/`).
- **Cierre técnico local adicional (2026-11-24):** revocación inmediata WebSocket `1008` en `NotificationHub` al ejecutar `/logout` y `/me/change-password` + revalidación `alarm()` (`3a.4`, E2E `worker-web-e2e.mjs` **12/12**); consumidores idempotentes de Cloudflare Queues `sms-mail` y `sms-jobs` + recálculo aislado por tenant de `rs_asistencia_mensual` y `rs_rendimiento_seccion` (`3b.1`); validación server-side Turnstile (`requireTurnstile`) + `<TurnstileField />` en los 6 formularios públicos y `frame-src https://www.google.com` en CSP (`3a.5`/`4.6`); sincronización de `docs/cloudflare/00_arquitectura_integrada.md` retirando `AuditChain` y `KioskGate` (`autopilot cf verificar --strict` **0/0**); `database` **59/59** y `backend` **21/21**. Pendiente del líder: `wrangler login`, secretos/llaves Turnstile, dominio de Email Sending y autorización de corte.
- **Workflows, plano `/ops` con Zero Trust Access y `MAILER` nativo (2026-11-24):** `LibretasWorkflow` (`pdf-lib` → R2 `sms-private`), `SiagieExportWorkflow` y `BackupWorkflow` (`sms-backups` NDJSON+SHA-256) + crons `*/15` y `0 7 * * *` (`3b.2`); endpoints `/api/v1/ops/*` con validación `Cf-Access-Jwt-Assertion` (`requireCloudflareAccess`, `5.5`) y plano de control en D1 (`tenant-control.ts`); envío transaccional nativo vía binding `MAILER` en `mailer.ts` y `sms-mail` (`1.10`); `00_arquitectura_integrada.md` §3–§4 sincronizada; `database` **62/62**, E2E `worker-web-e2e.mjs` **13/13** y `autopilot cf verificar --strict` **0/0**.
- **Paridad `.xlsx`, HTTP/KV y ensayo D1 remoto `2.8` (2026-11-24):** lector `.xlsx` nativo con `DecompressionStream('deflate-raw')` en `users-import` (`3b.3`); paridad CORS/`403 ORIGIN_DENIED`/`413 BODY_TOO_LARGE`/`400 INVALID_JSON` (`3a.1`); caché KV invalidada por revisión de tenant y lectura de `rs_rendimiento_seccion` en `analytics`; suite de paridad 21/21 del Worker (`worker-parity-suite.test.mjs`, `database` **71/71**); ensayo sintético remoto en D1 `sms-core`/`sms-audit` (`--via-cf`) **69/69 tablas idénticas** con restauración Time Travel a `0` filas (`2.8` / Compuerta E2); E2E `worker-web-e2e.mjs` **14/14** y `autopilot cf verificar --strict` **0/0**.
- **Etapa 2 — copia de fotos Supabase Storage → R2 (tarea 2.7):** script `database/d1/scripts/storage-to-r2.mjs` que copia las fotos de credenciales a `sms-private` con la misma clave que escribe la migración de datos y verifica cada objeto por SHA-256 al releerlo de R2. Probado solo con objetos sintéticos (`database` 52/52 y extremo a extremo con `wrangler r2 --local`). Corregido además el control de carpeta de salida de `pg-to-d1.mjs`, que en Windows rechazaba cualquier ruta. Sin ejecutar contra Supabase real.
- **Etapa 2 — migración de datos PostgreSQL → D1 (`database/d1/scripts/pg-to-d1.mjs`):** exportación por lotes con conversiones exactas por tipo, cálculo de `nombre_busqueda`, fotos `storage:` → R2 y manifiesto con conteo y huella por tabla; verificación contra D1 local o remota. Probada solo con datos sintéticos (10/10; 69/69 tablas idénticas en D1 local); la cadena de auditoría migrada verifica con el código del Worker. Sin ejecutar contra la base real.

### Agregado (`SDD-2026-033` — 2026-11-23)
- **Centro Integral de Credenciales Institucionales (`RF-26`, `RF-23`, `RF-60`):** reemplazo completo de la matriz QR simulada y avatares por códigos QR reales ISO/IEC 18004 (`qrcode`, corrección `Q`, margen 4), fotografías reales en Supabase Storage (bucket privado `credenciales-fotos` vía backend con `service_role` y URLs firmadas), y cobertura unificada de **Estudiantes (`EST`)**, **Personal y Docentes (`ADM`)** y **Practicantes (`PRA`)**.
  - Frontend: `CarnesQrPanel` con 3 pestañas, `FotoCredencialUploader` (archivo + cámara web con recorte 400×400 px), `CredencialCardPreview` (anverso y reverso), exportación PNG 300 DPI (`credencial-qr.ts`), plancha de impresión A4 CR80 (`LotePrintSheet`), soporte de foto/estamento en `KioscoPorteriaView` y página pública `/verificar/credencial/[codigo]`.
  - Backend y BD: rutas `/api/v1/credentials/*`, parser `GPA-{EST|ADM|PRA}-{token}`, migraciones `20261123000200_s2_credenciales_institucionales.sql` y `20261123000300_s2_storage_credenciales_fotos.sql` (pendientes de aplicar en Supabase remoto).

### Corregido (`SDD-2026-035` — 2026-11-23)
- **Sesión entre pestañas (`RF-01`):** la renovación del token usa un lock del navegador (Web Locks API) para que solo una pestaña renueve a la vez. Las pestañas comparten el token renovado (`BroadcastChannel`); una petición con 401 reintenta primero con el token vigente, y el canal de notificaciones reconecta sin renovar cuando el token ya cambió. Así las pestañas ya no se turnan renovando ni revocan la sesión al recargar. Se mantiene la revocación estricta ante reutilización, conforme a RFC 9700, sin margen de gracia.

### Corregido (`SDD-2026-034` — 2026-11-23)
- **Sesión (`RF-01`):** recargar una página de la intranet ya no revoca la sesión. El arranque y los paneles sin token comparten una sola renovación en `SessionProvider`, en lugar de enviar varios `POST /auth/refresh-token` con la misma cookie (el backend los trataba como robo, `REFRESH_REUSE`). Queda un caso residual (recargar mientras una renovación sigue en curso, o dos pestañas a la vez) que requiere decisión en el backend.

### Cambiado (`SDD-2026-032` — 2026-11-23, fase 4)
- **Modo oscuro en las pantallas de los 5 squads:** colores fijos migrados a tokens de tema o con variante `dark:`; tokens nuevos `line-warm`, `ink-soft`, `ink-muted` y `teal-deep`. Revisión con sesión: 43 rutas de la intranet con 0 fallos de contraste WCAG AA en oscuro. Los QR quedan sobre blanco para poder escanearse.
  - El chip CNEB "B" pasa a `amber-700`, que también corrige su contraste en claro.
  - El botón de tema queda activo para todos; `NEXT_PUBLIC_DARK_MODE=0` lo desactiva como interruptor de emergencia.

### Agregado (`SDD-2026-032` — 2026-11-23, fases 1–3)
- **Modo oscuro con preferencia personal:** tabla `preferencias_usuario` (aplicada en Supabase), `PATCH /api/v1/users/me/preferences` y `preferencias.tema` en `GET /api/v1/users/me`.
  - Frontend: next-themes en `<html>`, tokens oscuros en `globals.css`, botón sol/luna en la cabecera y opciones de tema en el menú de perfil. Shell, hub y `components/ui` usan tokens.
  - Oculto tras `NEXT_PUBLIC_DARK_MODE=1` hasta migrar los colores fijos de los squads (fase 4). El portal público, el kiosco y `(system)` quedan en claro.

### Agregado (`SDD-2026-031` — 2026-11-23)
- **Hub Central de Intranet (`/intranet` — `RF-02`, `RF-04`):** conexión de la sección **"Resumen Operativo"** a los endpoints reales de `/api/v1/*` mediante `frontend/modules/intranet/services/hub-kpis.service.ts`.
  - Renderiza 4 tarjetas KPI con datos reales de Supabase según el rol activo y permisos (`SUPERADMIN`/`DIRECTIVO`/`COORDINADOR_ACADEMICO`/`DOCENTE` vía `/analytics/*`, `APODERADO` vía `/guardians/students` + `/attendance/records` + `/portal/announcements`, `ESTUDIANTE` vía `/attendance/qr/:id` + `/attendance/records` + `/curriculum/activities`, y roles operativos vía `/academics/sections` + `/portal/announcements` + `/notifications/unread-count`), eliminando el aviso estático de falta de servicio.

### Eliminado (`SDD-2026-030` — 2026-11-23)
- **Frontend sin modo simulación:** se eliminaron el interruptor `mock-mode.ts`, los 13 simuladores "QA SIMULATOR", los 13 archivos `*.mock.ts`, los 3 estados QA y la sesión simulada. Ninguna pantalla ofrece ya "Usar Mock".
  - Los valores reales que vivían en los mocks (escala CNEB, código modular, etiquetas de trámites y documentos, página oficial de Facebook) pasaron a carpetas `constants/`.
  - Donde no hay backend (`RF-40`, `RF-43`, `RF-70`, archivo SIAGIE de `RF-78`, jornada docente, KPIs del hub) la pantalla muestra un aviso en lugar de datos de ejemplo.

### Corregido (`SDD-2026-029` — 2026-11-23)
- **Portal (`RF-85`):** `POST /portal/news` ya no inventa una publicación en Facebook. Con `compartirFacebook = true` responde `501 FACEBOOK_NOT_INTEGRATED` y el panel de difusión ya no ofrece la opción. La integración real sigue pendiente.

### Seguridad y pruebas (`SDD-2026-028` — 2026-11-23)
- **Login (`RF-01`):** la clave se compara solo contra la cuenta encontrada. Antes `crypt()` se evaluaba sobre todas las cuentas activas:
  - clave incorrecta: de 80 s a ~1 s;
  - clave correcta: de 6,5 s a ~1,3 s.

  Si la cuenta no existe, se compara contra un hash ficticio del mismo costo.
- **E2E contra Supabase:** `npm run test:e2e:supabase` (7 pruebas con relectura desde la BD y limpieza).
  - Recorre login y logout, el permiso de la analítica, los días no lectivos en el mapa diario, las notas con bloqueo optimista, la asistencia con justificación y la cartelera.
- **Pendientes documentados:**
  - Redis es obligatorio para cualquier sesión y falta en el despliegue;
  - `POST /portal/news` simula la publicación en Facebook (RF-85).

### Seguridad y añadido (`SDD-2026-027` — 2026-11-23)
- **BD — aislamiento por institución:** migración `20261122000300_s1_tenant_rls_tablas_heredadas`, aplicada en Supabase.
  - Añade `tenant_id`, FK compuestas y RLS a `carnes_escolares`, `asistencias_alumnos`, `asistencias_practicantes`, `avisos_inasistencia`, `evaluaciones`, `calificaciones`, `conclusiones_descriptivas` y `noticias_galeria`.
  - Sin contexto de institución, el rol de la aplicación ya no ve sus filas.
- **Analítica:** las lecturas de `/analytics/*` (salvo citas) exigen `reports:read`. Antes cualquier sesión, incluidas las de apoderados y estudiantes, podía leerlas.
- **RF-48:** nuevo `GET /analytics/attendance/daily-heatmap` y cuadrícula día × sección en *Mapas de calor › Asistencia*, sin los días no lectivos de RF-10.
- **RF-32 a RF-35:** analizados y bloqueados. Faltan el modelo de horario, de contrato y de reprogramación, y el contrato de API.

### Corregido (`SDD-2026-026` — 2026-11-22)
- **Squads 3 y 4 — Fase 2 de preparación para producción (`RF-38`, `RF-43`, `RF-47`–`RF-49`, `RF-56`):**
  - El padrón de la planilla, la asistencia del mapa de calor y las citas de la Ficha 360° ya no ocultan errores: solo un 403 se trata como "sin datos" (`emptyIfForbidden` en `modules/shared/api`).
  - Rectificación de notas (RF-43): con la API real ya no se registra una solicitud solo en el navegador; el botón queda deshabilitado y la bandeja avisa que el servicio no existe.
  - Ficha 360° (`GET /analytics/student/:id/radar-360`): sin datos devuelve `null` en vez de un promedio de 14 y de dimensiones fijas (100, 75, 50, 60); la vista muestra "—" y "Sin datos".
  - Mapa de calor: "—" en alumnos en riesgo cuando la sección no tiene registros de asistencia.

### Seguridad (`SDD-2026-025` — 2026-11-22)
- **Transversal / BD — cierre del acceso anónimo en Supabase (`RF-65`, `RF-68`):**
  - Nueva migración `20261122000200_s1_cerrar_acceso_anonimo_supabase.sql`: retira a `anon` y `authenticated` todo permiso sobre tablas, vistas, secuencias y funciones de `public` (también los de objetos futuros). Con la clave pública de Supabase ya no se pueden leer ni escribir calificaciones, asistencias, carnés, expedientes ni la bitácora, ni ejecutar funciones de operador.
  - Retirada la ejecución por `PUBLIC` de tres funciones `SECURITY DEFINER` ajenas al sistema (`gdpr_hard_delete`, `current_tenant_id`, `current_user_id`).
  - Aplicadas en la BD de pruebas la migración pendiente `20261122000100_s2_s5_cierre_brechas` (`SDD-2026-014`) y la nueva; `pgmigrations` registra 18.

### Corregido (`SDD-2026-024` — 2026-11-22)
- **Transversal — Fase E de la auditoría anti-mock (`RF-02`, `RF-04`):**
  - El hub de la intranet ya no muestra a usuarios reales KPIs fijos por rol ni el período "Año Lectivo 2026-II · Bimestre III"; en su lugar avisa que los indicadores aún no tienen servicio. En sesión simulada (`next dev`) se conservan.
  - La navegación de la intranet pasa de `mocks/hub.mock.ts` a `modules/intranet/config/navigation.config.ts`.
  - `useCoreSession()` expone `isSimulatedSession`.

### Corregido (`SDD-2026-023` — 2026-11-22)
- **Squad 5 / portal público — Fase D de la auditoría anti-mock (`RF-60`, `RF-69`, `RF-70`, `RF-71`, `RF-84`–`RF-86`):**
  - Cartelera, `/noticias` y `/noticias/[slug]` ya no muestran publicaciones de ejemplo ante errores o sin publicaciones: muestran el error o "Aún no hay … publicadas".
  - `/contacto`: el calendario cívico avisa que no está publicado (no hay endpoint público) y el formulario ya no genera un número de expediente falso; remite a la Mesa de partes virtual.
  - Mesa de partes: el seguimiento distingue "no encontrado" de un error del servicio y no muestra expedientes de ejemplo; el comprobante muestra el código de seguimiento, que es el que acepta el backend.
  - Los atajos de demostración (expedientes, tokens del verificador y carnés del kiosco) solo aparecen en el simulador de desarrollo.

### Corregido (`SDD-2026-022` — 2026-11-22)
- **Squad 2 — Fase C de la auditoría anti-mock (`RF-15`–`RF-35`, `RF-74`, `RF-78`):**
  - Matrícula, Asistencia de aula, Carnés QR, Horas SSU y Jornada docente ya no muestran datos de ejemplo ante errores o listas vacías: muestran el error con reintento o el estado vacío real.
  - Secciones y años lectivos salen de `/academics/sections` (y `/school/years`), no de listas fijas.
  - Al matricular ya no se inventa un código SIAGIE ni se fabrica la fila; tras matricular, cambiar estado, registrar o validar una jornada SSU se recarga desde el backend.
  - El registro y la conformidad SSU ya no ocultan errores; el formulario no trae personas precargadas y la meta de horas se muestra solo si existe.
  - La importación SIAGIE no envía filas de ejemplo en modo real (queda deshabilitada hasta leer el archivo).
  - Jornada docente: avisa que no hay endpoint en el backend en lugar de mostrar bloques de ejemplo.
  - Los datos que el backend no envía se muestran como `—` (`modules/shared/display.ts`).

### Corregido (`SDD-2026-021` — 2026-11-22)
- **Squad 1 — Fase B de la auditoría anti-mock (`RF-04`–`RF-14`, `RF-73`, `RF-75`, `RF-76`):**
  - Directorio, Roles, Apoderados, Mi perfil, Año escolar, Escalas y Notificaciones ya no muestran datos de ejemplo cuando el backend falla o devuelve listas vacías: muestran el error con reintento o el estado vacío real.
  - Los datos que el backend no devuelve (DNI del apoderado, grado/sección, código de ficha, documento en Mi perfil) se muestran como `—` en vez de valores inventados.
  - Tras crear un usuario, importar un CSV o crear un vínculo, la tabla se recarga desde el backend (antes se agregaban filas fabricadas en el navegador).
  - Las preferencias de notificación sin registro siguen la regla del backend (correo activado).
  - La campana de la intranet arranca vacía y avisa si no pudo cargar.
  - `/activar-apoderado` ya no ofrece un texto de consentimiento local cuando el oficial no está disponible, ni muestra un vínculo familiar de ejemplo.

### Corregido (`SDD-2026-020` — 2026-11-22)
- **Transversal — Fase A de la auditoría anti-mock (`RF-01`, `RF-23`, `RF-25`, `RF-60`, `RF-65`, `RF-66`):**
  - Kiosco: si `POST /attendance/sync-batch` falla, la cola IndexedDB se conserva (antes se vaciaba); solo se retiran los lotes confirmados y se informan las lecturas rechazadas.
  - Kiosco: se envía el QR leído (antes, el token de un carné de ejemplo) y se muestra la identidad que devuelve el backend; solo una caída de red se encola; `/attendance/scan` devuelve `codigo_siagie`.
  - Verificador QR público: ya no declara AUTÉNTICO un documento de demostración cuando el backend falla ni rellena datos ausentes; muestra el error sin dictamen.
  - Auditoría: el dictamen de la cadena usa el contrato real (`valid`, `totalRecords`, `errorIndex`) y deja de asumir "íntegra" ante errores; `/audit/logs` devuelve `hash_previo` y `hash_registro`.
  - `modules/shared/mock-mode.ts`: el modo simulación, el login simulado y las sesiones con JWT ficticio solo funcionan en `next dev`.

### Cambiado (`SDD-2026-019` — 2026-11-22)
- **Squad 1 — Catálogo único y tipado de permisos (`RF-04`, `RF-73`):**
  - `OFFICIAL_CORE_PERMISSIONS` en `squad_1_core/types/auth.types.ts` con los 20 códigos de `permisos_core`; `CorePermissionCode` ya no admite `| string` y el helper `hasPermission` hace que `tsc` rechace códigos inventados.
  - Se eliminan del frontend los códigos inexistentes (`users:write`, `roles:assign`, `school:write`, `notifications:read`, `enrollment:*`, `grades:write`, `documents:issue`, `students:manage`).
  - La matriz simulada de *Roles y permisos* (`admin-users.mock.ts`) es ahora idéntica al seed `rol_permisos_core`.

### Corregido (`SDD-2026-018` — 2026-11-22)
- **Squad 1 — Edición de Año escolar y Escalas CNEB con sesión real (`RF-07`, `RF-10`–`RF-14`):**
  - `SchoolConfigPanel.tsx` y `GradingScalesPanel.tsx` comprobaban `config:manage`, un permiso inexistente en `permisos_core`; ahora exigen `school:manage` y el rol de cada ruta de `school.routes.ts` (p. ej. sedes solo SUPERADMIN, aprobar escala SUPERADMIN/DIRECTIVO).
  - `hub.mock.ts` deja de usar `config:manage`; los usuarios QA de SUPERADMIN, DIRECTIVO y COORDINADOR_ACADEMICO reciben `school:read`/`school:manage` como en el seed.

### Cambiado (`SDD-2026-017` — 2026-11-22)
- **Squad 1 — Sidebar de la intranet reorganizado (`RF-04`, `RF-02`, `RF-76`):**
  - Menú por función en 5 secciones (Inicio/Avisos, Aula y evaluación, Registro académico, Secretaría y reportes, Administración) con 2 niveles como máximo y etiquetas cortas; perfil, portal y cierre de sesión en el pie fijo.
  - Configuración declarativa `frontend/modules/intranet/config/sidebar.config.ts`, que reutiliza los ítems y `allowedRoles` de `hub.mock.ts`; oculta padres sin hijos visibles y secciones vacías.
  - Escritorio 260/68 px con tooltip y flyout, atajo `Ctrl/Cmd + B`, cookie `sidebar_collapsed` leída en `app/(intranet)/layout.tsx`; drawer móvil por debajo de 768 px.
  - Auditoría de rutas, huérfanas y catálogo RBAC real en `docs/planeación/plan.md` §X.

### Corregido y Verificado (`SDD-2026-018` — 2026-11-22)
- **Integración:** merge de `dev` en `criterio-zapata`; el expediente transversal `SDD-2026-001` de la rama se renumera a `SDD-2026-017` por colisión de ID.
- **RF-25 (Squad 2):** `syncOfflineKioskBatch` ya no vacía la cola offline cuando el servidor falla; envía lotes de 250 y retira solo lo confirmado (`kiosco-staff.service.ts`, `kiosk-offline-queue.ts`).
- **Pruebas:** la suite Playwright se mueve a `frontend/e2e/` con `npm run test:e2e` (8/8); k6 declara 401/404 como respuestas esperadas (0 % de errores reales; verificador público p95 = 548 ms, por encima de 500 ms).
- **Documentación:** la matriz de RF se reclasifica contra el código (42 con backend + UI, 14 parciales, 9 sin endpoint, 1 bloqueado, 1 estático, 22 del Core) y el informe final pasa a 10 criterios cumplidos y 6 parciales.
- **Expediente:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-018/`](MODULOS/transversal_plataforma/SDD-2026-018/SPEC.md).

### Agregado (`SDD-2026-017` — Cumplimiento integral de los 16 criterios del trabajo final en `criterio-zapata`)
- **Caché Multi-Tenant y Telemetría (`Criterio 11`):** Implementado `TenantCacheService` en `backend/src/core/cache/cache.service.ts` con aislamiento por `tenant_id`, TTL, invalidación automática en mutaciones (`grades/batch`, `portal/announcements`, `portal/news`), cabecera `X-Cache: HIT | MISS`, endpoint `GET /api/v1/analytics/cache/stats` y pruebas unitarias en `backend/tests/cache-service.test.cjs` (2/2 OK).
- **SDDs IEEE 1016 de los 5 Squads y ADRs 006–013 (`Criterios 1, 2, 3, 4`):** Elaborados `sdd_squad_2.md` (24 RF), `sdd_squad_4.md` (14 RF) y `sdd_squad_5.md` (14 RF), formalizado `ADR-006-a-013-decisiones-consolidadas.md` y actualizada `docs/requirements/matriz-rf-arquitectura.md` (89/89 RF trazados).
- **Alineación de Contrato Frontend ↔ Backend en Squad 3 (`Criterio 7`):** Sincronizado payload `celdas`/`cells` entre `CalificacionesModuleView.tsx` y `PATCH /api/v1/grades/batch`.
- **Escalabilidad SQL, Suite E2E Playwright y Carga k6 (`Criterios 5, 6, 8, 9, 13`):** Añadidos `database/tests/escalabilidad-explain.test.mjs` (`EXPLAIN ANALYZE` < 100 ms, 3/3 OK), `tests/e2e/playwright.config.mjs`, `tests/e2e/sistema-escolar.spec.mjs` y `tests/k6/load-test-16-criterios.js`.
- **Carga de 1,000 Estudiantes Matriculados y Sincronización Resiliente:** Script `backend/src/scripts/seed-1000-estudiantes.ts` con carga vectorizada (`UNNEST`) en 27 secciones (Primaria y Secundaria) con Ley 29733 (AES-256-GCM + HMAC), 1,010 carnés QR emitidos, chunking de 250 registros en `AsistenciaModuleView.tsx` y timeout del pool ajustado a 15s.
- **Dominio/DNS/CDN, Informe Final y Guion de Presentación (`Criterios 10, 12, 14, 15, 16`):** Creados `docs/deployment/dominio-dns-cdn.md`, `docs/INFORME_FINAL_16_CRITERIOS.md` y `docs/GUION_PRESENTACION_16_CRITERIOS.md`.
- **Expediente SDD:** [`SDD_VERSIONES/MODULOS/transversal_plataforma/SDD-2026-017/`](MODULOS/transversal_plataforma/SDD-2026-017/SPEC.md).
### Agregado y Evolucionado (`SDD-2026-012` — 2026-11-21)
- **Squad 5: Secretaría Digital, Certificados y SIAGIE (Pantallas 36 y 37 — `RF-59` al `RF-64`, `RF-68`, `RF-86`, `RF-87`, `RF-88`):**
  - **Pantalla 36 (`/intranet/secretaria/libretas`, `/actas`, `/cuadro-merito` — `EmisionOficialPanel.tsx`):** emisión individual o en lote de libretas, actas finales y reportes de asistencia con huella SHA-256 y token de verificación (`POST /api/v1/documents/issue`), cuadro de mérito con podio dorado (`GET /api/v1/analytics/academic/merit-ranking`), repositorio con exportación CSV y modal de vista previa oficial con enlace a `/verificar/[token]`.
  - **Pantalla 37 (`/intranet/secretaria/mesa-partes`, `/certificados`, `/siagie` — `TramitesSiagiePanel.tsx`):** bandeja interna con derivación y respuesta oficial (`PATCH /api/v1/portal/mesa-partes/expedientes/:id/derivar`), solicitudes de constancias y certificados con aprobación sellada (`PATCH /api/v1/documents/requests/:id/resolve`) y exportación homologada SIAGIE con validación previa y posterior (`POST /api/v1/portal/siagie/exports`).
  - Resumen en `/intranet/libretas` (`SecretariaModuleView.tsx`), adaptador dual API real / simulación, `Squad5SecretariaDemoSimulator.tsx` (solo desarrollo) y menú del hub con las 6 rutas.
  - **0 imports de `primereact` en `frontend/modules/`:** se eliminaron `LoginForm.tsx` (sin uso) y `PrimeProvider` (sin componentes PrimeReact que lo requieran).
- **Corregido:** la vista anterior leía `tokenVerificacion` de `POST /documents/issue`, que responde `token_verificacion`.

### Agregado y Evolucionado (`SDD-2026-013` — 2026-11-22)
- **Squad 4 (Pantallas 32–35 — `RF-47` al `RF-58`, `RF-83`, `RF-89`):** migración a `shadcn/ui` con 0 imports de `primereact` en `squad_4_analitica`.
  - **Pantalla 32 (`/intranet/analitica/mapas-calor`):** mapa térmico de rendimiento y asistencia/puntualidad, comparativa por sección, ranking de riesgo y drill-down en `Sheet`.
  - **Pantalla 33 (`/intranet/analitica/tablero-directivo` y `/intranet/analitica/desercion`):** KPI por rol, alertas RF-55 paginadas, cumplimiento docente RF-83 y reporte diagnóstico RF-58 imprimible.
  - **Pantalla 34 (`/intranet/analitica/estudiante/[id]/360` y modal):** radar pentagonal SVG con las 5 dimensiones del backend y acuerdos de tutoría.
  - **Pantalla 35 (`/intranet/analitica/impacto-ssu` y `/intranet/citas`):** horas SSU IS-480 y agenda de citas (publicar franja, reservar, cancelar y acta).
  - Adaptador dual API real / simulación QA (`Squad4AnaliticaDemoSimulator`), menú del hub actualizado y props opcionales `closeLabel` / `closeButtonClassName` en `components/ui/sheet.tsx`.

### Agregado (`SDD-2026-014` — 2026-11-22)
- **Cierre de brechas BD Squads 2/4/5 y Portal de Difusión (`RF-32`–`RF-35`, `RF-48`, `RF-84`, `RF-85`, `RF-86`):**
  - Migración `20261122000100_s2_s5_cierre_brechas.sql`:
    - `asistencias_docentes` con bloques, ingreso/salida, horas generadas, estados `DICTADA/TARDANZA/JUSTIFICADA/REPROGRAMADA`, RLS ENABLE + FORCE y auditoría vía `fn_registrar_auditoria`;
    - `tenant_id` + RLS en `expedientes_movimientos` y `expedientes_adjuntos`;
    - `vm_asistencia_mensual` con la vista filtrada `v_asistencia_mensual`.
  - Pantalla `/intranet/secretaria/portal` (`PortalDifusionPanel.tsx`, shadcn/ui) para publicar y listar comunicados (`POST /api/v1/portal/announcements`) y noticias (`POST /api/v1/portal/news`), con entrada en el hub y pestaña "Portal web".
  - Se confirmó que las rutas antiguas y todos los `href` del hub tienen página.
  - No se eliminaron `backend/squad_3_calificaciones/` (Servicio M8, job `grades` de CI) ni `hola pericola/` (citado en `AGENTS.md`).

### Cambiado (`SDD-2026-015` — 2026-11-22)
- **Squad 5 — Portal Web (`RF-71`, `RF-84`, `RF-85`):** la portada pública usa fotos y videos reales del catálogo `docs/Photos.md` (rama `docs/catalogo-fotografico`) en lugar de la imagen genérica `hero-pabellon.webp`.
  - 17 fotos optimizadas a WebP en `frontend/public/campus/` y 2 videos en 720p (VID-01 entrada, VID-02 vista general) en `frontend/public/campus/videos/`.
  - Hero, Bento (con video real en el modal), Ambición, 4 Impulsores, 7 Grandes Cambios, vitrina de video y fondos `.hero-two` / `.hero-three`.
  - **Pendiente:** fotos de cultura/danzas, laboratorios UNSCH y preparación preuniversitaria; falta el archivo del video VID-07 `Horizontal_Actividades_Recreativas.mp4`.

### Agregado (`SDD-2026-016` — 2026-11-22)
- **Transversal — Pantallas de estado del sistema (`RF-01`, `RF-02`, `RF-04`, `RF-76`):**
  - Base compartida `frontend/modules/shared/system-states/` (shadcn/ui + ilustraciones SVG/CSS con contrato MDES M1/M2): carga global, skeleton, vacíos (primer uso, sin resultados, bandeja limpia), éxito, segundo plano, errores 400/401/403/404/429/500/502/503/504, sin conexión y actualización obligatoria.
  - Rutas `/400`, `/401`, `/403`, `/429`, `/error-servidor` (500), `/502`, `/504`, `/mantenimiento`, `/offline` y galería QA `/estados-sistema` (solo desarrollo); `not-found.tsx`, `error.tsx`, `global-error.tsx` y `loading.tsx`/`error.tsx`/`not-found.tsx` de la intranet.
  - Interceptor central: `ApiError` (status, código, `X-Request-Id`, `Retry-After`) y `apiFetch`; 503 → `/mantenimiento`, fallo de red → banner, `X-Min-App-Version` o *ChunkLoadError* → actualización obligatoria.
  - Sesión: refresh fallido → `/401?returnUrl=`, sin sesión → `/login?returnUrl=`, y el login vuelve a esa ruta; 403 de ruta dentro del shell sin cerrar sesión.
  - Backend: cabecera `X-Request-Id` por petición y `exposedHeaders` CORS.

### Corregido (`SDD-2026-011` — 2026-11-21)
- **Squad 3 (Planilla Modo Excel y portal de notas — `RF-37`, `RF-38`, `RF-42`, `RF-44`, `RF-45`, `RF-68`):**
  - Nuevo `GET /api/v1/grades/periods?anioLectivoId=` con `grades:read`: DOCENTE, ESTUDIANTE y APODERADO ya no reciben 403 al cargar los bimestres (antes se usaba `/school/years/:id/periods`, que exige `school:read`).
  - `Squad3PageShell` descuenta la barra lateral de la intranet: sin desborde horizontal en escritorio (1624 → 1366 px en un viewport de 1366 px).
  - La planilla no deja salir de una celda con nota fuera de 0–20 (Enter/Tab/↑/↓); antes el valor se descartaba sin aviso.

### Agregado y Evolucionado (`SDD-2026-010` — 2026-11-21)
- **Squad 2 (Bloque 3B): Kiosco QR Offline-First, Carnés Escolares QR, Practicantes SSU IS-480 y Jornada Docente (Pantallas 26, 27 y 28 — `RF-21`, `RF-25`, `RF-26`, `RF-28` al `RF-35`, `RF-74`):**
  - **Pantalla 26 (`/kiosco` standalone y pestaña en `/intranet/asistencia` — `KioscoPorteriaView.tsx`):** Terminal táctil de alto contraste (`< 200 ms`) con reloj digital en vivo (`tabular-nums`), detección `navigator.onLine`, input con autofoco para pistola QR o DNI `type="text"`, cola persistente en `IndexedDB` (`gpa_unsch_kiosco_db` + respaldo `localStorage`), historial de últimos 10 ingresos y sincronización masiva (`POST /api/v1/attendance/sync-batch` — `RF-21`, `RF-25`).
  - **Pantalla 26 (`/intranet/asistencia/carnes` — `CarnesQrPanel.tsx`):** Emisión individual y por sección de carnés escolares con código QR vectorial SVG nítido, DNI enmascarado (`****1204`) y rotación de token (`POST /api/v1/attendance/qr/issue` — `RF-26`).
  - **Pantalla 27 (`/intranet/practicantes/horas` y `/intranet/practicantes/fichas` — `PracticantesSsuPanel.tsx`):** Marcación de ingreso y salida de practicantes EPIS-UNSCH (`POST /api/v1/attendance/internships/check-in` — `RF-28`, `RF-29`), progreso hacia las 120 horas SSU IS-480 (`RF-30`), conformidad del Docente Guía (`PATCH /api/v1/attendance/internships/:id/validate` — `RF-74`) y **Ficha Oficial de Prácticas UNSCH (`RF-31`)**.
  - **Pantalla 28 (`/intranet/docentes/jornada` — `JornadaDocentePanel.tsx`):** Control de bloques lectivos de docentes contratados (`RF-32`), modal de justificación y reprogramación de sesiones (`RF-33`), consolidado mensual (`RF-34`), semáforo de cobertura en aula (`RF-35`) y `Squad2KioscoDemoSimulator.tsx` para QA.
  - Limpieza final de `AsistenciaModuleView.tsx` con **0 importaciones de `primereact`** en toda la carpeta `frontend/modules/squads/squad_2_asistencia/`.

### Agregado y Evolucionado (`SDD-2026-009` — 2026-11-21)
- **Squad 2 (Bloque 3A): Matrícula, Nóminas SIAGIE y Asistencia de Aula (Pantallas 24 y 25 — `RF-15` al `RF-20`, `RF-22`, `RF-23`, `RF-24`, `RF-27`, `RF-77`, `RF-78`):**
  - **Pantalla 24 (`/intranet/matricula` y `/intranet/matricula/nominas` — `MatriculaPadronPanel.tsx`):** Padrón de estudiantes con DNI enmascarado Ley N.° 29733 (`****1204`), alta de matrícula (`RF-15`, `RF-16`) con inputs `type="text"` para DNI/SIAGIE y emisión automática de Carné QR (`RF-26`), cambio de estado por traslado o retiro, emisión de **Nómina Oficial de Aula (`RF-19`)** imprimible, modal de **Importación Masiva Excel SIAGIE (`RF-78`)** con huella SHA-256 y consulta de **Plan Curricular CNEB y Carga Docente (`RF-17`, `RF-18`)**.
  - **Pantalla 25 (`/intranet/asistencia/aula` y `/intranet/asistencia/justificaciones` — `AsistenciaAulaPanel.tsx`):** Toma rápida de asistencia diaria en aula con acción masiva `"Marcar todos Presentes"` (`RF-20`), conmutador de 4 estados por fila (`P` / `T` / `F` / `J`) sincronizado con ingresos del Kiosco QR (`origen === 'KIOSCO_QR'`), guardado con disparo de avisos al apoderado (`RF-77`), banner y filtro de **Alertas de Ausentismo Crónico (`RF-24` — `>= 3` faltas injustificadas)**, bandeja y modal de **Justificación de Inasistencia / Tardanza (`RF-22`, `RF-23`)** y `Squad2AulaDemoSimulator.tsx` para QA.
  - Integración por pestañas en `AsistenciaModuleView.tsx` (`/intranet/asistencia`) preservando intacto el **Kiosco QR Portería & Carnés Offline-First** para el Bloque 3B.

### Agregado y Evolucionado (`SDD-2026-008` — 2026-11-21)
- **Squad 1 (Bloque 2B): Año Escolar, Escalas CNEB, Avisos y Auditoría Hash SHA-256 (Pantallas 17, 18, 19 y 20 — `RF-07`, `RF-10`, `RF-11`, `RF-12`, `RF-13`, `RF-14`, `RF-65`, `RF-66`, `RF-67`, `RF-68`, `RF-76`):**
  - **Pantalla 17 (`/intranet/configuracion/anio-escolar` — `SchoolConfigPanel.tsx`):** Sub-pestañas con `Tabs` para Año Lectivo y Periodos Bimestrales/Trimestrales (con confirmación en `Dialog` para activar año y cerrar periodo), Grados/Secciones con Aforo Máximo (`RF-14`), Sedes Multi-Tenant (`RF-10`), Días No Lectivos y Membrete Institucional con vista previa PDF (`RF-07`).
  - **Pantalla 18 (`/intranet/configuracion/escalas` — `GradingScalesPanel.tsx`):** Tabla comparativa de rangos CNEB (`AD: 18–20`, `A: 14–17`, `B: 11–13`, `C: 00–10`), creación de escalas en borrador y aprobación oficial con resolución normativa (`POST /api/v1/school/scales/:id/approve` — `RF-13`).
  - **Pantalla 19 (`/intranet/notificaciones` — `NotificationsCenterPanel.tsx`):** Bandeja de notificaciones internas con filtro (`Todas`, `No leídas`), confirmación de lectura, formulario de emisión de avisos institucionales (`notifications:send`) y configuración de preferencias de recepción por correo (`PUT /api/v1/notifications/preferences/:category`, con `SEGURIDAD` obligatoria — `RF-76`).
  - **Pantalla 20 (`/intranet/auditoria` — `AuditChainPanel.tsx`):** Bitácora inmutable de auditoría (`logs_auditoria`), filtros forenses, modal comparativo JSON (`payloadAnterior` vs `payloadNuevo`), verificador matemático de integridad de cadena hash SHA-256 (`GET /api/v1/audit/verify-chain` — `RF-66`), exportación PDF (`GET /api/v1/audit/export.pdf` — `RF-67`) y `Squad1ConfigDemoSimulator.tsx` para QA.
  - Eliminación total de importaciones de `primereact` en toda la carpeta `frontend/modules/squads/squad_1_core/` (`CoreModuleView.tsx` 100% migrado a `shadcn/ui`).

### Agregado y Evolucionado (`SDD-2026-007` — 2026-11-21)
- **Squad 1 (Bloque 2A): Personal, Roles RBAC, Apoderados y Perfil (Pantallas 16, 21, 22 y 23 — `RF-04`, `RF-05`, `RF-06`, `RF-08`, `RF-09`, `RF-68`, `RF-72`, `RF-73`, `RF-75`):**
  - Nuevas primitivas `shadcn/ui` en `frontend/components/ui/`: `table.tsx`, `tabs.tsx`, `select.tsx`, `switch.tsx` y `textarea.tsx`.
  - **Pantalla 16 (`/intranet/administracion/usuarios` — `UsersDirectoryPanel.tsx`):** Directorio escolar con DNI enmascarado (`****1234`), modal de desenmascarado auditado (`POST /api/v1/users/:id/document` — `RF-68` con motivo obligatorio `>= 10` caracteres), alta individual (`RF-05`), edición, invitación, baja/reactivación lógica (`RF-08`) e importación masiva CSV/Excel con vista previa (`RF-06`).
  - **Pantalla 21 (`/intranet/administracion/roles` — `RolesRbacPanel.tsx`):** Gestión de los 12 roles oficiales (`rol_usuario_enum`), asignación multirrol por usuario (`RF-04`) y matriz interactiva de los 20 permisos de `permisos_core` (`RF-73`).
  - **Pantalla 22 (`/intranet/administracion/apoderados` — `GuardiansManagementPanel.tsx`):** Padrón de vínculos apoderado-estudiante (`fichas_apoderados_verificados`), estado de consentimiento Ley N.° 29733 (`FIRMADO`, `PENDIENTE`, `REVOCADO`), creación de vínculo, invitación y revocación (`RF-75`).
  - **Pantalla 23 (`/intranet/perfil` — `MyProfilePanel.tsx`):** Autogestión de datos de contacto y cambio autónomo de contraseña (`RF-09`) con medidor de fortaleza en tiempo real, más `Squad1AdminDemoSimulator.tsx` para QA.

### Agregado y Evolucionado (`SDD-2026-006` — 2026-11-21)
- **Dashboard Shell y Hub Central (`/intranet`) — Squad 1 (`RF-02`, `RF-04`, `RF-76`):**
  - Nuevas primitivas `shadcn/ui` en `frontend/components/ui/`: `avatar.tsx`, `dropdown-menu.tsx` y `sheet.tsx`.
  - Construcción de `IntranetShell.tsx` (Sidebar fijo `lg:w-64` en desktop + `Sheet` en móvil solo para rutas `/intranet/*`, dejando limpias sin Sidebar las rutas `/login`, `/recuperar-*` y `/activar-*`).
  - Topbar sticky (`h-16`) con breadcrumb dinámico, Año Lectivo activo (`2026-II · Bimestre III`), Conmutador Rápido de Rol (`RF-04`), Campana de Notificaciones en Tiempo Real (`RF-76` vía `request('/notifications/unread-count')` y `subscribeNotifications()`) y Detector de Inactividad (`RF-02`) con modal preventivo de 60 segundos (`tabular-nums`).
  - Nueva vista `IntranetHubView.tsx` con banner de bienvenida personalizado, 4 KPIs contextuales por los 12 roles oficiales, tarjetas filtradas por los 20 permisos de `permisos_core` e `IntranetHubDemoSimulator.tsx` para conmutación instantánea de roles en `development`.

### Agregado y Evolucionado (`SDD-2026-005` — 2026-11-21)
- **Zona Pública: Cartelera Digital, Noticias con Galería y Calendario Cívico (`/`, `/noticias`, `/noticias/[slug]`, `/contacto`) — Squad 5 (`RF-69`, `RF-70`, `RF-84`, `RF-85`):**
  - Integración de `CarteleraDigitalSection.tsx` en Inicio (`/`) con filtro por categoría y modal de lectura íntegra sin salir de la página (`RF-69`), respetando `landing-design-guardian`.
  - Evolución de `/noticias` y creación de la ruta dinámica `/noticias/[slug]` con galería fotográfica institucional interactiva y enlace al feed oficial de Facebook (`RF-84`, `RF-85`).
  - Incorporación del **Calendario Cívico y Días No Lectivos Interactivo (`RF-70`)** en `/contacto` filtrable por mes y por nivel educativo (`Inicial`, `Primaria`, `Secundaria`).
  - Conexión resiliente a `GET /api/v1/public/portal/:codigoModular` mediante `publicGet` con fallback automático, `PortalPublicDemoSimulator.tsx` para QA y limpieza de los 3 warnings de ESLint en `Home.tsx`.

### Agregado y Evolucionado (`SDD-2026-004` — 2026-11-21)
- **Mesa de Partes Virtual Pública (`/tramites/consulta`) — Squad 5 (`RF-69`, `RF-86 / CU-TRA-01`):**
  - Construcción de la ruta pública `/tramites/consulta` bajo arquitectura desacoplada conectada a `POST /api/v1/public/mesa-partes/submit` y `GET /api/v1/public/mesa-partes/track/:codigo` mediante `publicPost` y `publicGet` de `client.ts`.
  - Conmutador de 2 pestañas: **Consultar Expediente** (con línea de tiempo vertical de derivaciones `movimientos[]`, estados semánticos y pronunciamiento oficial) y **Nueva Solicitud o Trámite** (validación Zod para DNI 8 dígitos con ceros iniciales / CE / RUC 11 dígitos, teléfono 9 dígitos, contador de caracteres, cláusula Ley N.° 29733 y Comprobante Digital de Recepción con código copiable), más `MesaPartesDemoSimulator.tsx` para pruebas QA en `development`.

### Agregado y Evolucionado (`SDD-2026-003` — 2026-11-21)
- **Verificador Criptográfico Público QR (`/verificar/[token]` y `/verificar`) — Squad 5 (`RF-60 / CU-REP-02`):**
  - Migración del verificador público QR a arquitectura desacoplada en `frontend/modules/squads/squad_5_secretaria/` preservando `GET /api/v1/public/verify/:token` mediante `publicGet` y respetando intactos `Navbar` y `Footer` de `(landing)`.
  - Nueva ruta `/verificar` con buscador manual de código/token, dictámenes diferenciados (`AUTENTICO`, `REVOCADO`, `NO_ENCONTRADO`), DNI enmascarado Ley N.° 29733 (`****1204`), hash SHA-256 de 64 caracteres con botón `"Copiar Hash"` y barra `VerifierDemoSimulator.tsx` en `development`.

### Agregado, Corregido y Evolucionado (`SDD-2026-002` — 2026-11-21)
- **Cliente HTTP Común (`frontend/modules/shared/api/client.ts`):**
  - Corrección del fallo `Unexpected token 'I', "Internal S"... is not valid JSON` en `parseEnvelope<T>` mediante lectura con `response.text()` y normalización de errores texto plano (`500`/`502`) al sobre canónico ADR-005 `SERVER_ERROR`.
- **Autoservicio de Acceso y Vínculo Familiar (`/recuperar-clave`, `/restablecer-clave`, `/activar-cuenta`, `/activar-apoderado`) — Squad 1 (`RF-03`, `RF-05`, `RF-75`):**
  - Migración completa de `AccessLinkForm.tsx` a `SelfServiceView.tsx` con primitivas **shadcn/ui** (`0` clases `p-inputtext` / `p-button`).
  - Pre-llenado inteligente de `?token=` y `?codigo=`, medidor de fortaleza de contraseña en tiempo real (`>= 8` caracteres, letra, número y confirmación), bloque legal Ley N.° 29733 con scroll controlado y fallback garantizado, pantalla de éxito guiada y barra `SelfServiceDemoSimulator.tsx` para pruebas QA en `development`.

### Agregado / Corregido — Squad 3 (`SDD-2026-001`, 2026-11-21)
- **Migración del módulo de Calificaciones (M8) a `shadcn/ui` + `lucide-react`** con rutas granulares: `/intranet/calificaciones/{planilla,conclusiones,actividades,rectificaciones}` y `/intranet/mis-calificaciones` (Pantallas 29, 30 y 31; `RF-36`–`RF-46`, `RF-79`–`RF-82`). Expediente: [`MODULOS/squad_3_calificaciones/SDD-2026-001/`](MODULOS/squad_3_calificaciones/SDD-2026-001/SPEC.md).
- **Corregido:** el autoguardado enviaba `{ cells }` a `PATCH /api/v1/grades/batch` (el backend exige `{ celdas }` → 400); y se usaba `anio_lectivo_id` como `periodoId` (ahora `GET /api/v1/school/years/:id/periods`).
- Primitivas `shadcn/ui` en `frontend/components/ui/`, tokens semánticos institucionales en `globals.css`/`tailwind.config.ts`, dependencias `@radix-ui/*` y `tailwindcss-animate`.
- Menú del hub en `frontend/modules/intranet/mocks/hub.mock.ts` con submenú del Squad 3.
- RF-40 y RF-43 sin endpoint backend: modelados en estado de sesión y señalados en la UI.

### Agregado y Evolucionado (`SDD-2026-001` — 2026-11-21)
- **Login Unificado Multirrol (`/login`) — Squad 1 (`RF-01`, `RF-02`, `RF-04`):**
  - Migración de la capa visual de `/login` a **shadcn/ui** bajo diseño Split-Screen institucional (`#4F000B` Borgoña, `#FAF7F3` Marfil, `#AF8846` Dorado, `#D04343` Destructivo) conservando intacta la conexión HTTP real hacia `POST /api/v1/auth/login` en `SessionProvider.tsx`.
  - Primitivas base creadas en `frontend/components/ui/`: `button`, `input`, `label`, `card`, `badge`, `alert`, `checkbox`, `separator`, `dialog`, `radio-group` y `form`.
  - Validación con `react-hook-form` + `zod` para correo institucional o DNI de 8 dígitos (`type="text"` con preservación de ceros iniciales), detección de `CapsLock`, banner de cierre por inactividad (`?reason=inactivity`), temporizador regresivo `MM:SS` (`tabular-nums`) y modal `Dialog` de selección de rol activo (`RF-04`).
  - Simulador desacoplado de desarrollo `LoginDemoSimulator.tsx` (exclusivo para `NODE_ENV === 'development'`) con autocompletado para los 12 roles oficiales de `rol_usuario_enum`.

### Agregado (Infraestructura documental y gobernanza)
- **Control interno de versiones SDD (`SDD_VERSIONES/`):** Establecimiento permanente del sistema de trazabilidad y control de cambios con SDD conectado al repositorio real y a Git.
  - Documentos centrales: `README.md`, `CHANGELOG.md`, `VERSIONES.md`, `MAPA_MODULOS.md`, `TRAZABILIDAD.md`.
  - Plantillas operativas: `SPEC.md`, `PLAN.md`, `TASKS.md`, `IMPLEMENTACION.md`, `TESTING.md`, `RELEASE.md`.
  - Carpetas por módulos reales (`MODULOS/squad_1_core`, `squad_2_asistencia`, `squad_3_calificaciones`, `squad_4_analitica`, `squad_5_secretaria`, `transversal_plataforma`) y `RELEASES/`.
  - Persistencia en [`AGENTS.md`](../00-gobernanza-y-alcance/directivas-agentes-y-squads.md) (§ 8) y referencia cruzada en [`.agents/rules/sdd_rules.md`](../00-gobernanza-y-alcance/reglas-ingenieria/sdd-rules.md).
  - **Base Git verificada al momento de adopción:** rama `feat/landing-secciones`, commit `29498ae` (integrando `dev` `bdd2fe6`).

---

## Línea Base Histórica Previa en Git (Referencia verificable sin expediente SDD previo)

Los siguientes hitos ya existían en el historial de Git del repositorio **antes** de la adopción de `SDD_VERSIONES/` (se listan únicamente como contexto de partida comprobado en `git log`, sin inventar expedientes SDD retroactivos):

- **`29498ae` / `b6a4ea0` / `26acaa5`:** Actualización de secciones/páginas del portal web (`frontend/modules/landing/`, `frontend/app/(landing)/`) y ajuste de artefactos/plataforma Flutter en `.gitignore`.
- **`4c8c58e` (`9efa31f`):** Integración inicial de rutas de backend para Squads 2–5 (`academics.routes.ts`, `attendance.routes.ts`, `curriculum.routes.ts`, `analytics.routes.ts`, `documents.routes.ts`, `grades.routes.ts`, `portal.routes.ts`), soporte SSL en `config/database.ts` y pruebas `backend/tests/squads-endpoints.test.cjs`.
- **`bdd2fe6` (`9ecdf1c`, `8d4dc5b`, `f3c29a9`):** Reconstrucción de identidad cromática institucional borgoña en landing y actualización de evidencia de Sprint 8 (`docs/project-health/AVANCE_2026-11-16.md`).
- **Sprints 1–8 del Core y M8:** Construcción del Core de Squad 1 (`auth`, `users`, `school`, `guardians`, `notifications`, `audit`), migraciones SQL versionadas en `database/migrations/`, contratos OpenAPI en `packages/contracts/` y servicio independiente M8 en `backend/squad_3_calificaciones/`.
