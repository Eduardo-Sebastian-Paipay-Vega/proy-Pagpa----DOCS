# Especificación de Pantallas — Módulo: analitica

Proyecto: **school-management-system** · Stack: `Next.js` (PrimeReact, shadcn/ui + Radix UI) · Pantallas: **6**.

---

## SCR-035 — Analitica (`/intranet/analitica`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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

## SCR-036 — Desercion (`/intranet/analitica/desercion`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica/desercion` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica/desercion.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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

## SCR-037 — 360 (`/intranet/analitica/estudiante/[id]/360`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica/estudiante/[id]/360` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica/estudiante/[id]/360.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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

## SCR-038 — Impacto ssu (`/intranet/analitica/impacto-ssu`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica/impacto-ssu` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica/impacto-ssu.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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

## SCR-039 — Mapas calor (`/intranet/analitica/mapas-calor`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica/mapas-calor` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica/mapas-calor.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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

## SCR-040 — Tablero directivo (`/intranet/analitica/tablero-directivo`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/analitica/tablero-directivo` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/analitica/tablero-directivo.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** IntranetShell + EnterpriseSidebar (260/68px) + Vista Fija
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
