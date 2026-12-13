# Registro de Implementación — `SDD-2026-013`

## 1. Resumen de lo Implementado
- Migración a `shadcn/ui` y desacoplamiento del Squad 4 en las Pantallas 32–35.
- Rutas granulares, adaptador dual API/simulación y Ficha 360° reutilizable (página y modal).
- Cero imports de `primereact` en el módulo.

## 2. Archivos Modificados, Creados o Eliminados
| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Creado | `frontend/modules/squads/squad_4_analitica/types/analitica.types.ts` | Contratos `Api*` y modelos de vista |
| Creado | `frontend/modules/squads/squad_4_analitica/utils/analitica.utils.ts` | Escala CNEB, enmascarado RF-68, tonos y formatos |
| Creado | `frontend/modules/squads/squad_4_analitica/mocks/analitica.mock.ts` | Datos ficticios deterministas |
| Creado | `frontend/modules/squads/squad_4_analitica/services/analitica.service.ts` | Adaptador dual |
| Creado | `frontend/modules/squads/squad_4_analitica/state/squad4-qa.store.ts` | Modo API/simulación y pico de alertas |
| Creado | `frontend/modules/squads/squad_4_analitica/hooks/useAnaliticaDataSource.ts` | Fuente activa y carga de recursos |
| Creado | `frontend/modules/squads/squad_4_analitica/components/Squad4Shared.tsx` | Shell, navegación, badges, KPI e impresión |
| Creado | `frontend/modules/squads/squad_4_analitica/components/MapasCalorPanel.tsx` | Pantalla 32 |
| Creado | `frontend/modules/squads/squad_4_analitica/components/TableroDirectivoPanel.tsx` | Pantalla 33 (tablero y deserción) |
| Creado | `frontend/modules/squads/squad_4_analitica/components/FichaEstudiante360View.tsx` | Pantalla 34, radar SVG y `Ficha360Dialog` |
| Creado | `frontend/modules/squads/squad_4_analitica/components/ImpactoSsuCitasPanel.tsx` | Pantalla 35 |
| Creado | `frontend/modules/squads/squad_4_analitica/components/Squad4AnaliticaDemoSimulator.tsx` | Barra QA (solo `development`) |
| Modificado | `frontend/modules/squads/squad_4_analitica/AnaliticaModuleView.tsx` | Resumen con KPI reales, accesos y cuadro de mérito en `shadcn/ui` |
| Creado | `frontend/app/(intranet)/intranet/analitica/{mapas-calor,tablero-directivo,desercion,impacto-ssu}/page.tsx` | Rutas delgadas |
| Creado | `frontend/app/(intranet)/intranet/analitica/estudiante/[id]/360/page.tsx` | Ruta dinámica de la Ficha 360° |
| Creado | `frontend/app/(intranet)/intranet/citas/page.tsx` | Ruta de citas |
| Modificado | `frontend/modules/squads/index.ts` | Exportación de los 4 paneles |
| Modificado | `frontend/modules/intranet/mocks/hub.mock.ts` | 5 entradas de menú del Squad 4 |
| Modificado | `frontend/components/ui/sheet.tsx` | Props opcionales `closeLabel` y `closeButtonClassName` |

## 3. Decisiones Técnicas y Notas de Integración
- **Radar sin cambios de dimensiones.** El radar usa las 5 dimensiones que calcula el backend (Rendimiento, Asistencia y Puntualidad, Competencias CNEB, Participación Familiar, Convivencia). No usa las del pedido (Puntualidad y Evaluaciones como ejes propios), para no cambiar el contrato de `radar-360`.
- **Reserva de citas solo para APODERADO en API real.** El backend toma al usuario actual como apoderado si no recibe `apoderadoUsuarioId`, y no existe endpoint para resolverlo.
- **Cancelación tardía.** Una cancelación a menos de 24 h del inicio se envía como `CANCELACION_TARDIA`.
- **Observaciones de tutoría reales.** Las observaciones de la Ficha 360° salen de `GET /analytics/appointments` (citas `REALIZADA` con acuerdos).

## 4. Referencias Git y Recuperación
| Campo | Valor observado |
|---|---|
| **Rama** | `sebas` |
| **Commit previo (base)** | `f1d89cdf` |
| **Commit del cambio** | `b07e7d12` (código del Squad 4 incluido en el commit conjunto con el Squad 5 `SDD-2026-012`; este expediente se registra después) |
| **Comando de comparación** | `git diff f1d89cdf b07e7d12 -- frontend/modules/squads/squad_4_analitica frontend/app/(intranet)/intranet/analitica frontend/app/(intranet)/intranet/citas` |
| **Comando de reversión segura** | `git restore --source f1d89cdf -- <rutas del Squad 4>` y nuevo commit (revertir `b07e7d12` completo también desharía el trabajo del Squad 5) |
