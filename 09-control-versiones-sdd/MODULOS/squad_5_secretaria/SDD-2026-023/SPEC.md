# Especificación del Cambio — `SDD-2026-023`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-023` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (portal público `frontend/modules/landing/` y páginas `app/(landing)/`; toca también `squad_2_asistencia/components/KioscoPorteriaView.tsx`) |
| **Squad / Responsable** | Squad 5 / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-60` (verificador QR), `RF-69` (cartelera), `RF-70` (calendario cívico), `RF-71` (portal), `RF-84`, `RF-85` (noticias), `RF-86` (Mesa de partes y seguimiento); `RF-21`, `RF-25` (kiosco, solo atajos de prueba) |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-22` |
| **Estado** | `Verificado parcialmente` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Auditoría `/mock-free-audit` (Tiempo 1) del 2026-11-22 — **Fase D**, hallazgos H-15, H-16 y H-17 |

## 2. Problema o Necesidad

- **H-15** — `portal-public.service.ts`: si el backend fallaba o no había publicaciones, la cartelera, `/noticias` y `/noticias/[slug]` mostraban comunicados y noticias de ejemplo; fechas y autoría inventadas (`2026-11-20`, "Noviembre 2026", "Secretaría Académica"); el detalle abría una noticia de ejemplo mientras cargaba o si no existía y sus relacionadas salían del mock. El calendario cívico de `/contacto` siempre era de ejemplo (no hay endpoint público). El formulario de `/contacto` mostraba "¡Trámite ingresado!" con un número `MPV-2026-…` generado en el navegador, sin llamar al backend.
- **H-16** — `mesa-partes.service.ts`: el seguimiento devolvía expedientes de ejemplo ante errores y ocultaba cualquier fallo como "no encontrado"; un trámite recién creado se consultaba desde una caché del navegador con movimientos fabricados; el comprobante y el seguimiento usaban el número de expediente, pero el backend solo busca por código de seguimiento. La vista arrancaba con un código de ejemplo.
- **H-17** — Atajos de demostración visibles fuera del simulador: expedientes de ejemplo en Mesa de partes, tokens de ejemplo en el verificador QR y carnés de prueba en el kiosco (que disparaban lecturas reales con tokens ficticios).

## 3. Objetivo y Alcance

- **Objetivo:** que las páginas públicas no muestren ni generen datos ficticios fuera del modo simulación de `next dev`, y que ante un fallo muestren el error real o un estado vacío.
- **Dentro del alcance:** los archivos listados en `IMPLEMENTACION.md`.
- **Fuera del alcance:** endpoint público del calendario cívico (`RF-70`); relleno con ceros del documento en el envío de Mesa de partes (el backend exige 8 dígitos); Fase E (KPIs del hub, navegación en `hub.mock.ts`, *dead endpoints*, retirar `mocks/`).

## 4. Criterios de aceptación

1. Con el backend apagado, la cartelera, `/noticias` y `/noticias/[slug]` muestran el error y 0 publicaciones de ejemplo; sin publicaciones muestran "Aún no hay … publicadas".
2. `/contacto` no muestra eventos de ejemplo ni genera números de expediente; remite a la Mesa de partes virtual.
3. El seguimiento distingue "no encontrado" (404) de un error del servicio y nunca muestra expedientes de ejemplo.
4. El comprobante muestra el código de seguimiento, y "seguir ahora" lo usa.
5. Los atajos de demostración solo aparecen en modo simulación.
6. `npm run lint` (0 errores) y `npm run build` correctos en frontend.
