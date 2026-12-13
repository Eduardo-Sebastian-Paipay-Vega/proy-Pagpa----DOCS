# Tareas — `SDD-2026-016`

- [x] T1 Detectar stack (Next.js 15, shadcn/ui, tokens UNSCH) y MDES instalado.
- [x] T2 Capa de movimiento: `mdes-base.css`, `system-states.css` y `mdes.config.json` (validado y auditado).
- [x] T3 Componentes base (14) e índice `modules/shared/system-states/index.ts`.
- [x] T4 Interceptor `ApiError` / `apiFetch` / eventos en `modules/shared/api/client.ts`.
- [x] T5 Rutas de sistema y archivos especiales de Next (raíz e intranet).
- [x] T6 `SessionProvider` (401 → `/401`, `returnUrl`, loader) y `LoginView` (`returnUrl`, error de red).
- [x] T7 Guard 403 de ruta en `IntranetShell`; bandeja vacía en `NotificationsCenterPanel`.
- [x] T8 Backend: `X-Request-Id` y `exposedHeaders`.
- [x] T9 Galería QA `/estados-sistema` (solo desarrollo).
- [x] T10 Verificación (lint, tipos, build, auditorías, navegador).
- [ ] T11 (Pendiente, squads) Usar `ApiErrorState`, `SkeletonScreen`, `EmptyState`, `SuccessState` y `BackgroundProcessingState` en sus vistas de datos y procesos largos.
- [ ] T12 (Pendiente, Squad 1) Emitir `X-Min-App-Version` y responder 429 con `Retry-After` donde aplique.
