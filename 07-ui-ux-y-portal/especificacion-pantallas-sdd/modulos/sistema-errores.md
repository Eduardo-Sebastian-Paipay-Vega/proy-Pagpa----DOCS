# Especificación de Pantallas — Módulo: sistema-errores

Proyecto: **school-management-system** · Stack: `Next.js` (PrimeReact, shadcn/ui + Radix UI) · Pantallas: **13**.

---

## SCR-014 — Sesión expirada / No autenticado (`/401`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/401` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Sesión expirada / No autenticado
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-015 — Acceso restringido por RBAC (`/403`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/403` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Acceso restringido por RBAC
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-016 — Recurso o ruta no encontrada (`/404`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/404` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Recurso o ruta no encontrada
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-017 — Error interno con traceId (`/500`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/500` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Error interno con traceId
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-018 — Mantenimiento / Servicio degradado (`/503`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/503` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Mantenimiento / Servicio degradado
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-019 — Sin conexión de red (`/offline`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/offline` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Sin conexión de red
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-020 — 400 (`/400`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/400` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /400.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-021 — 429 (`/429`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/429` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /429.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-022 — 502 (`/502`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/502` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /502.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-023 — 504 (`/504`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/504` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /504.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-026 — Error servidor (`/error-servidor`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/error-servidor` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /error-servidor.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-027 — Estados sistema (`/estados-sistema`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/estados-sistema` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /estados-sistema.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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

## SCR-073 — Mantenimiento (`/mantenimiento`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/mantenimiento` · **Grupo:** `system` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** publico

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /mantenimiento.
1. Usuario accede a la ruta validando sesión/rol si aplica.
2. Visualiza información principal o completa el formulario.
3. Ejecuta la acción primaria y recibe confirmación o feedback de error.

### 3. Propuesta de Layout y Componentes
- **Layout:** SystemStateCenteredLayout (Error / Estado del sistema)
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
