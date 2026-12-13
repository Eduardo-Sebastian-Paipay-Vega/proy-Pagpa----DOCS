# Especificación de Pantallas — Módulo: secretaria

Proyecto: **school-management-system** · Stack: `Next.js` (PrimeReact, shadcn/ui + Radix UI) · Pantallas: **8**.

---

## SCR-063 — Secretaria (`/intranet/secretaria`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria.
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

## SCR-064 — Actas (`/intranet/secretaria/actas`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/actas` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/actas.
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

## SCR-065 — Certificados (`/intranet/secretaria/certificados`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/certificados` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/certificados.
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

## SCR-066 — Cuadro merito (`/intranet/secretaria/cuadro-merito`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/cuadro-merito` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/cuadro-merito.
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

## SCR-067 — Libretas (`/intranet/secretaria/libretas`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/libretas` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/libretas.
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

## SCR-068 — Mesa partes (`/intranet/secretaria/mesa-partes`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/mesa-partes` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/mesa-partes.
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

## SCR-069 — Portal (`/intranet/secretaria/portal`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/portal` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/portal.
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

## SCR-070 — Siagie (`/intranet/secretaria/siagie`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/secretaria/siagie` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/secretaria/siagie.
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
