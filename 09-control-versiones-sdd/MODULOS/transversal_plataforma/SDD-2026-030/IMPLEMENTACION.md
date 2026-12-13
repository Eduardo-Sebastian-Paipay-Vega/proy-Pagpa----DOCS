# Implementación — `SDD-2026-030`

## Resumen

103 archivos del frontend cambiados (538 líneas añadidas, 10 364 eliminadas; incluye los 3 archivos del frontend de `SDD-2026-029`). Base `95ed8276`, rama `sebas`, sin commit.

## Archivos eliminados (31)

- `frontend/modules/shared/mock-mode.ts`
- Simuladores: `intranet/components/IntranetHubDemoSimulator.tsx`, `landing/components/PortalPublicDemoSimulator.tsx`, `squad_1_core/components/{Login,SelfService,Squad1Admin,Squad1Config}DemoSimulator.tsx`, `squad_2_asistencia/components/Squad2{Aula,Kiosco}DemoSimulator.tsx`, `squad_3_calificaciones/components/Squad3NotasDemoSimulator.tsx`, `squad_4_analitica/components/Squad4AnaliticaDemoSimulator.tsx`, `squad_5_secretaria/components/{MesaPartes,Squad5Secretaria,Verifier}DemoSimulator.tsx`
- Mocks: `intranet/mocks/hub.mock.ts`, `landing/mocks/portal-public.mock.ts`, `squad_1_core/mocks/{admin-users,auth,school-audit,self-service}.mock.ts`, `squad_2_asistencia/mocks/{kiosco-staff,matricula-aula}.mock.ts`, `squad_3_calificaciones/mocks/calificaciones.mock.ts`, `squad_4_analitica/mocks/analitica.mock.ts`, `squad_5_secretaria/mocks/{mesa-partes,secretaria-digital,verification}.mock.ts`
- Estados QA: `squad_3_calificaciones/state/squad3-qa.store.ts`, `squad_4_analitica/state/squad4-qa.store.ts`, `squad_5_secretaria/state/squad5-qa.store.ts`
- `squad_5_secretaria/services/verification-registry.ts`

## Archivos nuevos (valores reales recuperados de los mocks)

- `frontend/modules/squads/squad_1_core/constants/institucion.ts`: código modular por defecto y rangos CNEB (AD 18–20, A 14–17, B 11–13, C 0–10).
- `frontend/modules/landing/constants/portal.ts`: código modular del portal y URL de la página oficial de Facebook.
- `frontend/modules/squads/squad_5_secretaria/constants/mesa-partes.ts`: código modular, etiquetas de trámite y estados de expediente.
- `frontend/modules/squads/squad_5_secretaria/constants/verification.ts`: etiquetas de tipo de documento y registro "no encontrado".

## Decisiones

- **Sin backend → aviso, no ejemplo:** `RF-40` (borradores de practicante), `RF-43` (rectificaciones), `RF-70` (calendario cívico), `RF-78` (lectura del archivo SIAGIE), jornada docente (`RF-32`–`RF-35`) y KPIs del hub muestran un aviso o un estado vacío.
- **Permisos:** se quitó el atajo `isMock || hasAnyRole(...)`; los botones dependen solo de los roles reales de la sesión. El backend sigue siendo la autoridad.
- **Sesión:** `SessionProvider` ya no acepta sesiones simuladas; el login solo usa `POST /auth/login`.
- **Tipos:** se retiraron `SimulatorMode`, `DataSourceMode`, `PortalSimulatorMode`, `MesaPartesSimulatorMode`, `VerifierSimulatorMode` y el campo `mode` de las fuentes de datos.
- **Emisión de documentos:** `REPORTE_ASISTENCIA` (sin valor en `tipo_documento_escolar_enum`) aparece como "no disponible" en lugar de "solo simulación".

## Referencias Git

- Base: `95ed8276` (`sebas`). Sin commit; los archivos eliminados quedaron preparados con `git rm` y los nuevos `constants/` con `git add -N`.
