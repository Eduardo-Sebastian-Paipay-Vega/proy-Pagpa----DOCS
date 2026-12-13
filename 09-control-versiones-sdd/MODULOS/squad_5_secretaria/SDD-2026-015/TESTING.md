# Evidencia de Pruebas y Verificación — `SDD-2026-015`

## 1. Entorno de Verificación
| Campo | Detalle |
|---|---|
| **Fecha de ejecución** | `2026-11-22` |
| **Rama / Commit evaluado** | `sebas` sobre `d3bf75dc`, sin commit |
| **Servicios activos (si aplica)** | Servidor de desarrollo Next.js en `localhost:3003`; sin BD viva |

## 2. Comandos Ejecutados y Resultados Reales
| Verificación | Directorio | Comando exacto | Resultado real | Observaciones / Alcance |
|---|---|---|---|---|
| Lint Frontend | `frontend/` | `npm run lint` | `0 errores, 1 aviso` | Aviso previo en `app/layout.tsx` (`no-page-custom-font`) |
| Tipos Frontend | `frontend/` | `npx tsc --noEmit -p .` | `OK` | — |
| Build Frontend | `frontend/` | `npm run build` | `No ejecutado` | Otra sesión tenía un servidor de desarrollo usando `.next/` en esta carpeta |
| Auditor PrimeReact | `.` | — | `No aplica` | Sin componentes PrimeReact en los archivos tocados |

## 3. Verificación en navegador
- `/_next/image` responde `200` para las fotos nuevas y `/campus/videos/entrada-planteles.mp4` responde `200`.
- La portada no carga `/hero-pabellon.webp` (0 referencias en el DOM).
- Modal "Ver el video": reproduce `vista-general-planteles.mp4` (1280 px, `paused: false`).
- Vitrina "Construyendo lo que el futuro necesita": reproduce `entrada-planteles.mp4`.
- Consola sin errores.
