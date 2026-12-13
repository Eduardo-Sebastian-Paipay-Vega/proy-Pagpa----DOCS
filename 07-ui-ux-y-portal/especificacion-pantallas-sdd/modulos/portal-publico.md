# Especificación de Pantallas — Módulo: portal-publico

Proyecto: **school-management-system** · Stack: `Next.js` (PrimeReact, shadcn/ui + Radix UI) · Pantallas: **19**.

---

## SCR-001 — Inicio del portal público (`/`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Inicio del portal público
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-002 — Página pública /niveles (`/niveles`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/niveles` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /niveles
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-003 — Página pública /admision (`/admision`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/admision` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /admision
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-004 — Página pública /servicios (`/servicios`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/servicios` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /servicios
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-005 — Página pública /por-que-elegirnos (`/por-que-elegirnos`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/por-que-elegirnos` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /por-que-elegirnos
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-006 — Página pública /noticias (`/noticias`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/noticias` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /noticias
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-007 — Página pública /proyecto (visión general del proyecto digital IS-480) (`/proyecto`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/proyecto` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-71
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /proyecto (visión general del proyecto digital IS-480)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-008 — Página pública /proyecto/intranet (desarrollo de la intranet escolar) (`/proyecto/intranet`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/proyecto/intranet` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-71
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /proyecto/intranet (desarrollo de la intranet escolar)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-009 — Página pública /proyecto/app-asistencias (hoja de ruta Fase 3) (`/proyecto/app-asistencias`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/proyecto/app-asistencias` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-71
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /proyecto/app-asistencias (hoja de ruta Fase 3)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-010 — Página pública /proyecto/equipo (5 squads SSU IS-480) (`/proyecto/equipo`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/proyecto/equipo` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-71
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /proyecto/equipo (5 squads SSU IS-480)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-011 — Página pública /testimonios (`/testimonios`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/testimonios` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /testimonios
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-012 — Página pública /contacto (`/contacto`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/contacto` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Página pública /contacto
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-074 — Detalle de noticia (SSR, indexable; 404 real si el slug no existe — SDD-2026-043) (`/noticias/[slug]`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/noticias/[slug]` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Detalle de noticia (SSR, indexable; 404 real si el slug no existe — SDD-2026-043)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-077 — Consulta de trámite de Mesa de Partes. Pública pero noindex + no-referrer (SDD-2026-042) (`/tramites/consulta`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/tramites/consulta` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Consulta de trámite de Mesa de Partes. Pública pero noindex + no-referrer (SDD-2026-042)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-078 — Verificador público de documentos. Pública pero noindex + no-referrer (SDD-2026-042) (`/verificar`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/verificar` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-60
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Verificador público de documentos. Pública pero noindex + no-referrer (SDD-2026-042)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-079 — Resultado de verificación por token QR. Pública pero noindex + no-referrer (SDD-2026-042) (`/verificar/[token]`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/verificar/[token]` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-60
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Resultado de verificación por token QR. Pública pero noindex + no-referrer (SDD-2026-042)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-080 — Verificación de credencial. Pública pero noindex + no-referrer (SDD-2026-042) (`/verificar/credencial/[codigo]`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/verificar/credencial/[codigo]` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** RF-60
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Verificación de credencial. Pública pero noindex + no-referrer (SDD-2026-042)
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-081 — Horarios (`/institucional/horarios`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/institucional/horarios` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /institucional/horarios.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---

## SCR-082 — Plana docente (`/institucional/plana-docente`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/institucional/plana-docente` · **Grupo:** `public` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /institucional/plana-docente.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** LandingShell (Portal Público aislado)
- Header de pantalla + acciones (PrimeReact, shadcn/ui + Radix UI)
- Contenedor principal (Tabla/Cards/Detalle)

### 4. Campos / Columnas y Validaciones
_Completar campos y validaciones antes de pasar a código productivo._

### 5. Estados UI y Responsividad
- **Loading:** Skeleton Screen replicando geometría real (/system-state-screens)
- **Empty:** Empty State con CTA contextual (first-use / no-results)
- **Error:** Manejo 400/401/403/500 con traceId y acción de recuperación
- **Móvil (<768px):** Móvil <768px: filtros apilados, formularios 1 columna y scroll horizontal en tablas (/responsividad)

### 6. Contrato Frontend-First y Criterios de Aceptación
- **Endpoints previstos:** Definir desde routes-map.json
- [ ] Usa exclusivamente tokens de docs/diseno/design-tokens.json (cero hex hardcoded) con contraste WCAG 2.2 AA.
- [ ] Cubre estados Loading, Empty, Error y Success sin pantallas en blanco.
- [ ] Funciona en móvil (390px) y escritorio (1440px) sin desbordamiento horizontal.

---
