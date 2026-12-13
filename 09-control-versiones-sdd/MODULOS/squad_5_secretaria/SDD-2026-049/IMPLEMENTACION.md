# Registro de Implementación — `SDD-2026-049`

- **Rutas creadas:** `/proyecto`, `/proyecto/intranet`, `/proyecto/app-asistencias`, `/proyecto/equipo` como Server Components delgados en `frontend/app/(landing)/proyecto/`.
- **Componentes y vistas:** se reutilizó `InstitutionalPageHeader`, `SectionContainer`, `SectionHeading`, `FadeUp`, `Card`, `Badge` y `Button` siguiendo la estética de `SDD-2026-045`.
- **Navegación:** `Navbar.tsx` incorpora el botón desplegable `Proyecto` con cierre por `Escape`, clic fuera y cambio de ruta; cada opción dentro del panel es un `<Link>` directo. `Footer.tsx` añade enlace rápido y enlace directo en la barra de créditos IS-480.
- **Alcance y privacidad:** `/proyecto/app-asistencias` aclara explícitamente que la app móvil corresponde a **Fase 3 (Post-Piloto)** y `/proyecto/equipo` publica solo los nombres/roles de los líderes de squad definidos en `AGENTS.md` sin correos ni teléfonos personales.
