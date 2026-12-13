# Datos de diseño — school-management-system

Fuente única de verdad generada desde `docs\diseno\design-tokens.json`. Fecha: 2026-12-13. Esquemas: light.

## 1. Identidad de marca (sistema interno)
| Rol | Hex | HSL (shadcn/ui) |
| :--- | :---: | :---: |
| Primario | `#1D4ED8` | `224 76% 48%` |
| Primario oscuro | `#1E3A8A` | `224 64% 33%` |
| Acento | `#0EA5E9` | `199 89% 48%` |
| Superficie | `#FFFFFF` | `0 0% 100%` |
| Texto base | `#0F172A` | `222 47% 11%` |

## 2. Estados y utilidades
| Estado | Hex |
| :--- | :---: |
| Éxito | `#16A34A` |
| Error | `#DC2626` |
| Advertencia | `#D97706` |
| Información | `#2563EB` |

## 3. Portal público / Landing (scope aislado)
- **Selector aislado:** `.landing-page`
- **Primario landing:** `#1D4ED8` · **Acento landing:** `#0EA5E9`
- **Rutas públicas:** `/`, `/niveles`, `/admision`, `/servicios`, `/por-que-elegirnos`, `/noticias`, `/proyecto`, `/proyecto/intranet`, `/proyecto/app-asistencias`, `/proyecto/equipo`, `/testimonios`, `/contacto`, `/login`

## 4. Tipografía, geometría y accesibilidad
- **Sans:** `Inter, system-ui, sans-serif`
- **Heading:** `Plus Jakarta Sans, Inter, sans-serif`
- **Radio base:** `0.75rem` · **Sidebar:** `260px` / `68px`
- **Foco global:** `3px solid #3B82F6` (offset `3px`)
