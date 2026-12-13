# Implementación — `SDD-2026-017`

## Arquitectura de información resultante

| Sección | Ítems (sub-ítems) |
|---|---|
| *(anclaje)* | Inicio · Avisos (badge de no leídos) |
| Aula y evaluación | Asistencia (Resumen, Asistencia de aula, Justificaciones, Carnés escolares QR, Kiosco de portería) · Calificaciones (Resumen, Planilla Modo Excel, Conclusiones MINEDU, Actividades y plazos, Rectificaciones) · Mis calificaciones · Citas con apoderados |
| Registro académico | Matrícula (Padrón y matrícula, Nóminas SIAGIE) · Prácticas SSU (Control de horas, Ficha oficial SSU) · Jornada docente |
| Secretaría y reportes | Analítica (Resumen, Mapas de calor, Tablero directivo, Alertas de deserción, Impacto SSU) · Documentos oficiales (Resumen, Libretas y boletas, Actas y asistencia, Cuadro de mérito, Certificados) · Mesa de partes · Exportación SIAGIE · Portal web |
| Administración | Usuarios y roles (Consola integrada, Personal y cuentas, Roles y permisos, Apoderados) · Configuración (Año escolar y sedes, Escalas CNEB) · Auditoría |
| *(pie fijo)* | Mi perfil · Portal institucional · Cerrar sesión |

Los 40 ítems del catálogo siguen en el menú; ninguno se eliminó. `/intranet/analitica/estudiante/[id]/360` mantiene abierto *Analítica* vía `matchPrefixes`.

## Decisiones

- Colores del sidebar con tokens de `tailwind.config.ts` (`brand`, `brand-dark`, `accent-ivory`, `accent-gold`, `utility-error`); los fondos dorados translúcidos usan hex porque los tokens `var(--…)` no admiten modificador de opacidad en Tailwind 3.
- La identidad institucional y el perfil activo (RF-04) quedan en la cabecera del sidebar; se eliminó el badge decorativo de código de módulo.

## Referencias Git

Base `35002cf1` (`sebas`). Commit `d31bdf0b` en `sebas` (sin push).
