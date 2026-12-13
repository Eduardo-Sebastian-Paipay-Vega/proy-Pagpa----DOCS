# Especificación del Cambio — `SDD-2026-058`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-058` |
| **Versión objetivo / asociada** | `Sin liberar` (`PATCH`) |
| **Módulo real** | `squad_1_core` |
| **Squad / Responsable** | Squad 1 — Core y Seguridad / Agente (Claude Code) por pedido del líder |
| **RF / RNF / CU vinculados** | `RF-07`, `RF-72`, `RF-75` / `CU-USR-08` |
| **Rama Git de trabajo** | `dev` (sin commit) |
| **Fecha de creación** | `2026-11-28` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

## 2. Problema o Necesidad

La interfaz del flujo de apoderados pedía y mostraba datos que el backend no usa:

1. `/activar-apoderado` (`SelfServiceView purpose="guardian"`) pedía **DNI del apoderado** y **DNI del estudiante**. Se validaban en el navegador, pero `submitSelfServiceFlow` nunca los enviaba a `POST /api/v1/guardians/activate`.
2. `GuardiansManagementPanel` mostraba un **"Código de Vinculación Único" `VINC-2026-XXXX`** calculado en el navegador (hash FNV de los IDs) e indicaba compartirlo con el apoderado. El backend no conoce ese código y exige un token de ≥ 32 caracteres (`z.string().min(32)`), así que escribirlo **siempre fallaba**.

El único mecanismo real es el token de un solo uso (72 h) que envía `POST /api/v1/guardians/invitations` por correo a `/activar-apoderado?codigo=...&token=...`.

## 3. Objetivo y Alcance

- **Objetivo:** que la UI pida y muestre solo lo que el backend valida.
- **Dentro del alcance:**
  - Quitar los campos de DNI de `/activar-apoderado` y su validación.
  - Rotular el token como "Código de invitación (enlace del correo)" y exigir ≥ 32 caracteres, igual que el backend.
  - Quitar del panel el código `VINC-2026-XXXX`, su botón "Copiar código" y los textos que lo mencionaban; explicar el flujo real (vínculo → invitación por correo → el apoderado crea su contraseña → ingresa con correo o DNI).
  - Actualizar `docs/MATRIZ_VISIONES_POR_RUTA.md`.
- **Fuera del alcance:** cambios en backend, en el contrato de la API o en la BD. Tampoco cambia la regla de que la pantalla pida contraseña cuando la cuenta del apoderado ya existe (el backend la ignora en ese caso).

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend | `frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx` | Modificación |
| Frontend | `frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx` | Modificación |
| Documentación | `docs/MATRIZ_VISIONES_POR_RUTA.md` | Modificación |

## 5. Criterios de Aceptación

- `/activar-apoderado` no muestra campos de DNI.
- El panel de apoderados no genera ni muestra códigos `VINC-*`.
- `npm run lint` (0 errores) y `npm run build` OK en `frontend/`.
