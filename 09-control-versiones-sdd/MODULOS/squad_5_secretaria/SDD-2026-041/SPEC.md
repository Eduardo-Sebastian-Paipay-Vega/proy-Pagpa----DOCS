# Especificación del Cambio — `SDD-2026-041`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-041` |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`, `frontend/public/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional Público) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-26` |
| **Estado** | `Verificado` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

Se incorporó la imagen `Patrón Andino Peruano en Línea Fina.png` (`1672 × 941`, RGB con fondo cálido `#FEFCF7`) para emplearla temporalmente como fondo ilustrado continuo en bucle de la landing institucional mientras se perfeccionan las ilustraciones vectoriales. Se requería convertirla a formato web (`.webp`), remover el fondo sólido para volverla transparente, suavizar la intensidad cromática y montarla en bucle continuo sin costuras detrás del contenido claro de la landing.

---

## 3. Objetivo y Alcance

- **Objetivo:** Convertir la imagen a `frontend/public/patron-andino-linea-fina.webp` con canal alfa transparente y bordes suavizados para repetición en mosaico (`repeat`), e integrarla en `<LandingAndeanPatternBackground />` con opacidad y saturación atenuadas.
- **Regla crítica de alcance:** No modificar textos, botones, tarjetas, tipografía, navbar, hero, footer ni el comportamiento `lg:sticky` de `DeliveryThemesSection.tsx`.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Activos Públicos) | `frontend/public/patron-andino-linea-fina.webp` | Crear (conversión desde `Patrón Andino Peruano en Línea Fina.png` y retiro del original) |
| Frontend (Landing) | `frontend/modules/landing/components/LandingAndeanPatternBackground.tsx` | Modificar |
| Frontend (Landing Secciones) | `BentoSection.tsx`, `AmbitionSection.tsx`, `FocusDriversSection.tsx`, `GameChangersSection.tsx`, `DeliveryThemesSection.tsx`, `StrengthsStatsSection.tsx`, `CarteleraDigitalSection.tsx` | Modificar (retiro de `border-b`/`border-t border-neutral-200/80` divisorio) |

---

## 5. Criterios de Aceptación

1. **CA-01:** El archivo `frontend/public/patron-andino-linea-fina.webp` es formato `webp`, dimensiones `1672×941`, `hasAlpha: true`, sin fondo sólido ni halo blanco en los trazos.
2. **CA-02:** `<LandingAndeanPatternBackground />` renderiza el patrón en bucle 2D (`bg-repeat`, `backgroundSize: 'clamp(480px, 55vw, 860px) auto'`) con opacidad (`opacity-[0.20] md:opacity-[0.24]`), saturación suavizada (`saturate-[0.88]`) y velo editorial central (`rgba(252,251,249,0.16)`) sin líneas divisorias entre secciones ni bloqueo de eventos (`pointer-events-none select-none z-0`).
3. **CA-03:** `audit_primereact.py`, `npm run lint`, `npm run worker:check`, `tsc --noEmit` y `npm run build:vinext` pasan con `0` errores.
