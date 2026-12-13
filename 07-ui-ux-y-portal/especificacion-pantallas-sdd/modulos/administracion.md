# Especificación de Pantallas — Módulo: administracion

Proyecto: **school-management-system** · Stack: `Next.js` (PrimeReact, shadcn/ui + Radix UI) · Pantallas: **7**.

---

## SCR-029 — Administracion (`/intranet/administracion`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion.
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

## SCR-030 — Anio escolar (`/intranet/administracion/anio-escolar`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/anio-escolar` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/anio-escolar.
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

## SCR-031 — Apoderados (`/intranet/administracion/apoderados`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/apoderados` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/apoderados.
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

## SCR-032 — Escalas (`/intranet/administracion/escalas`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/escalas` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/escalas.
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

## SCR-033 — Roles (`/intranet/administracion/roles`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/roles` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/roles.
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

## SCR-034 — Usuarios (`/intranet/administracion/usuarios`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/usuarios` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/usuarios.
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

## SCR-083 — Cursos (`/intranet/administracion/cursos`)

### 1. Trazabilidad y Acceso
- **Ruta URL:** `/intranet/administracion/cursos` · **Grupo:** `internal` · **Estado:** `SPEC` · **Datos:** `FRONTEND_FIRST_STUB`
- **Requisitos Funcionales (RF):** Por asignar
- **Casos de Uso (CU):** Por asignar
- **Roles RBAC:** Por definir

### 2. Propósito y Flujo de Usuario
- **Propósito:** Pantalla para la ruta /intranet/administracion/cursos.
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
