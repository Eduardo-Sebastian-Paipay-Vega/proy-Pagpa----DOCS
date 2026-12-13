# Lista de Tareas — `SDD-2026-013`

## Checklist de Ejecución
- [x] Auditoría de la vista y de `analytics.routes.ts`
- [x] Contratos, mocks, servicio dual y estado QA
- [x] Paneles de las Pantallas 32–35 y simulador
- [x] Rutas granulares, limpieza de `AnaliticaModuleView.tsx` y menú del hub
- [x] `tsc`, lint, auditor y recorrido en navegador
- [ ] Verificación visual final del radar tras ampliar el `viewBox` (pendiente)
- [x] Código incluido en `b07e7d12` (commit conjunto con el Squad 5); expediente SDD pendiente de commit

## Desglose Técnico de Tareas
| ID | Tarea | Archivo(s) objetivo | Estado |
|---|---|---|---|
| `TASK-01` | Tipos API y de vista | `frontend/modules/squads/squad_4_analitica/types/analitica.types.ts` | Hecho |
| `TASK-02` | Utilidades CNEB, RF-68 y formatos | `.../utils/analitica.utils.ts` | Hecho |
| `TASK-03` | Datos ficticios deterministas | `.../mocks/analitica.mock.ts` | Hecho |
| `TASK-04` | Adaptador dual | `.../services/analitica.service.ts` | Hecho |
| `TASK-05` | Estado QA y hooks | `.../state/squad4-qa.store.ts`, `.../hooks/useAnaliticaDataSource.ts` | Hecho |
| `TASK-06` | Paneles P32–P35 | `.../components/{MapasCalorPanel,TableroDirectivoPanel,FichaEstudiante360View,ImpactoSsuCitasPanel,Squad4Shared,Squad4AnaliticaDemoSimulator}.tsx` | Hecho |
| `TASK-07` | Vista resumen sin HTML ad hoc | `.../AnaliticaModuleView.tsx` | Hecho |
| `TASK-08` | Rutas App Router | `frontend/app/(intranet)/intranet/{analitica/mapas-calor,analitica/tablero-directivo,analitica/desercion,analitica/estudiante/[id]/360,analitica/impacto-ssu,citas}/page.tsx` | Hecho |
| `TASK-09` | Exportaciones y menú | `frontend/modules/squads/index.ts`, `frontend/modules/intranet/mocks/hub.mock.ts` | Hecho |
| `TASK-10` | Props opcionales del `Sheet` | `frontend/components/ui/sheet.tsx` | Hecho |
