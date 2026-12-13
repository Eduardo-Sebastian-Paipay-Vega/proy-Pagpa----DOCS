# Registro de Implementación — `SDD-2026-001`

## 1. Resumen de lo Implementado

Se evolucionó la pantalla `/login` (Squad 1 — Core y Seguridad) hacia la arquitectura desacoplada Frontend-First y el sistema de diseño institucional **shadcn/ui** (`#4F000B` Borgoña, `#FAF7F3` Marfil, `#AF8846` Dorado, `#D04343` Destructivo), cubriendo `RF-01`, `RF-02` y `RF-04` sin sobrescribir ni alterar la integración real de `SessionProvider.tsx` con `POST /api/v1/auth/login`.

---

## 2. Archivos Modificados, Creados o Eliminados

| Acción | Ruta real del archivo | Detalle del cambio |
|---|---|---|
| Modificado | `frontend/app/globals.css` | Inclusión de tokens semánticos `shadcn/ui` mapeados a la paleta institucional UNSCH sin tocar reglas `.bbd-*` del landing. |
| Modificado | `frontend/tailwind.config.ts` | Exposición de colores `primary`, `secondary`, `destructive`, `muted`, `card`, `popover`, `border`, `input`, `ring`, `background`, `foreground` y `accent.DEFAULT` conservando sub-claves previas. |
| Creado | `frontend/components/ui/button.tsx` | Primitiva `Button` con variantes institucionales y `cva`. |
| Creado | `frontend/components/ui/input.tsx` | Primitiva `Input` con anillo de foco accesible `#8F1025`. |
| Creado | `frontend/components/ui/label.tsx` | Primitiva `Label` sobre `@radix-ui/react-label`. |
| Creado | `frontend/components/ui/card.tsx` | Primitivas `Card`, `CardHeader`, `CardTitle`, `CardDescription`, `CardContent`, `CardFooter`. |
| Creado | `frontend/components/ui/badge.tsx` | Primitiva `Badge` con variantes `default`, `secondary`, `accent`, `destructive`, `warning`, `outline`. |
| Creado | `frontend/components/ui/alert.tsx` | Primitivas `Alert`, `AlertTitle`, `AlertDescription`. |
| Creado | `frontend/components/ui/checkbox.tsx` | Primitiva `Checkbox` accesible (`role="checkbox"`). |
| Creado | `frontend/components/ui/separator.tsx` | Primitiva `Separator` horizontal/vertical. |
| Creado | `frontend/components/ui/radio-group.tsx` | Primitivas `RadioGroup` y `RadioGroupItem` para selección de rol activo (`RF-04`). |
| Creado | `frontend/components/ui/dialog.tsx` | Primitivas `Dialog`, `DialogContent`, `DialogHeader`, `DialogTitle`, `DialogDescription`, `DialogFooter`. |
| Creado | `frontend/components/ui/form.tsx` | Integración tipada con `react-hook-form` (`Form`, `FormField`, `FormItem`, `FormLabel`, `FormControl`, `FormDescription`, `FormMessage`). |
| Creado | `frontend/modules/squads/squad_1_core/types/auth.types.ts` | Contratos estrictos con los 12 roles de `rol_usuario_enum`, metadatos por rol y sobre canónico ADR-005. |
| Creado | `frontend/modules/squads/squad_1_core/mocks/auth.mock.ts` | Usuarios mock por cada uno de los 12 roles oficiales (con DNIs con ceros iniciales y usuarios multirrol) + errores simulados `401` y `423`. |
| Creado | `frontend/modules/squads/squad_1_core/services/auth.service.ts` | Adaptador que delega al login real por defecto (`NEXT_PUBLIC_USE_MOCKS=false`) y habilita simulación bajo demanda. |
| Creado | `frontend/modules/squads/squad_1_core/components/LoginDemoSimulator.tsx` | Barra flotante discreta para `NODE_ENV === 'development'` libre de errores de hidratación SSR/CSR. |
| Creado | `frontend/modules/squads/squad_1_core/components/LoginView.tsx` | Vista Split-Screen responsiva con validación Zod, detección `CapsLock`, banner `?reason=inactivity`, temporizador `MM:SS` (`tabular-nums`) y modal `Dialog` multirrol (`RF-04`). |
| Modificado | `frontend/modules/squads/squad_1_core/SessionProvider.tsx` | Extensión retrocompatible con `AuthApiError`, `activeRole`, `setActiveRole` y `applySimulatedSession`. |
| Modificado | `frontend/app/(intranet)/login/page.tsx` | Página delgada con metadata institucional y `<Suspense>` envolviendo `<LoginView />`. |

---

## 3. Decisiones Técnicas y Notas de Integración

- Se conservó intacto `frontend/modules/intranet/components/LoginForm.tsx` para evitar romper cualquier importación existente desde `@/modules/intranet`.
- El campo de usuario utiliza `type="text"` con validación Zod (`/^\d{8}$/` o email válido) para garantizar que los DNIs que inician con `0` (frecuentes en Ayacucho) nunca pierdan dígitos.
- En `SessionProvider.tsx`, `login` retorna ahora `Promise<CoreUser>` manteniendo total compatibilidad con consumidores previos que esperan `Promise<void>`.

---

## 4. Referencias Git y Recuperación

| Campo | Valor observado |
|---|---|
| **Rama** | `dev` |
| **Commit previo (base)** | `b28e9b51` |
| **Commit del cambio** | Pendiente de commit local en `dev` |
| **Comando de comparación** | `git diff b28e9b51 -- frontend/` |
| **Comando de reversión segura** | `git restore --source b28e9b51 -- frontend/app/(intranet)/login/page.tsx frontend/modules/squads/squad_1_core/SessionProvider.tsx frontend/app/globals.css frontend/tailwind.config.ts` |
