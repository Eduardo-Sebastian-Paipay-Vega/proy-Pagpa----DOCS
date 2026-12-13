# Especificación del Cambio — `SDD-2026-038`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-038` |
| **Versión objetivo / asociada** | `Sin liberar / v0.2.0` (`PATCH`) |
| **Módulo real** | `squad_5_secretaria` (`frontend/modules/landing/`) |
| **Squad / Responsable** | Squad 5 — Secretaría y Portal Web |
| **RF / RNF / CU vinculados** | `RF-71` (Portal Web Institucional Público) |
| **Rama Git de trabajo** | `dev` |
| **Fecha de creación** | `2026-11-26` |
| **Estado** | `En implementación` |
| **Registro urgente posterior** | `No` |

---

## 2. Problema o Necesidad

En la portada pública (`/`):
1. **Sección "Nuestros 3 Ejes de Ejecución" (`DeliveryThemesSection.tsx`):** las tres tarjetas (`PERSONAS` roja `#C32942`, `EXCELENCIA` amarilla/ámbar `#ED7B32` y `ENTORNO` verde `#287548`) estaban dispuestas como bloques estáticos en una columna simple sin efecto de mazo apilado ni despliegue progresivo al bajar con el scroll o interactuar en escritorio y móvil.
2. **Sección "Áreas prioritarias / Nuestras Fortalezas" (`StrengthsStatsSection.tsx`):** las gráficas de barras horizontales y sus contadores numéricos (incluyendo *"Impulsando la base académica y científica"*, *"Potenciando nuestros sectores de innovación y cultura"* y *"Sectores de oportunidad y proyección"*) se renderizaban de forma estática sin animación de crecimiento progresivo ni conteo numérico ascendente al hacer scroll.

---

## 3. Objetivo y Alcance

- **Objetivo:**
  1. Rediseñar las 3 tarjetas de `DeliveryThemesSection.tsx` como un mazo de tarjetas más compactas y ligeramente inclinadas ("chuecas"), con orden de apilamiento **Roja arriba (`PERSONAS`, `z-30`) → Amarilla en medio (`EXCELENCIA`, `z-20`) → Verde abajo (`ENTORNO`, `z-10`)**, que comienzan apiladas una sobre otra (la verde debajo de la amarilla y la amarilla debajo de la roja) y a medida que el usuario baja con el scroll (en escritorio o con el dedo en móvil) o pasa el cursor, se van deslizando suavemente hacia abajo hasta desplegarse en cascada.
  2. Dotar a cada gráfica de `StrengthsStatsSection.tsx` de animaciones sincronizadas al entrar en el viewport al bajar con el scroll: las barras horizontales crecen suavemente desde `0` hasta su tope porcentual (`scaleX` con `origin-left` y spring/cubic-bezier) mientras los números de las barras y el indicador gigante suben contando desde `0` hasta su tope numeral (`tabular-nums`) con un remate elástico ("boom" animado) al alcanzar el valor máximo.
- **Dentro del alcance:**
  - `frontend/modules/landing/components/DeliveryThemesSection.tsx`
  - `frontend/modules/landing/components/StrengthsStatsSection.tsx`
- **Fuera del alcance:**
  - No se modifican rutas ni componentes de la intranet ni del backend.

---

## 4. Archivos Reales Afectados

| Capa | Ruta real del archivo | Tipo de cambio |
|---|---|---|
| Frontend (Landing) | `frontend/modules/landing/components/DeliveryThemesSection.tsx` | Modificar |
| Frontend (Landing) | `frontend/modules/landing/components/StrengthsStatsSection.tsx` | Modificar |

---

## 5. Requisitos y Criterios de Aceptación

1. **CA-01 (Apilamiento y orden Z en Ejes de Ejecución):** La tarjeta roja (`PERSONAS`) queda arriba (`z-30`), la tarjeta amarilla/naranja (`EXCELENCIA`) queda en medio (`z-20`, debajo de la roja) y la tarjeta verde (`ENTORNO`) queda abajo (`z-10`, debajo de la amarilla), con dimensiones más compactas de tarjeta y rotación ligera asimétrica.
2. **CA-02 (Animación suave al bajar y pasar el cursor en desktop y móvil):** Al hacer scroll hacia abajo (tanto con rueda de mouse en desktop como deslizando con el dedo en móvil) o al pasar el cursor sobre el mazo, las tarjetas amarilla y verde descienden suavemente desde detrás de la tarjeta roja hasta quedar desplegadas una tras otra con física spring de `framer-motion`, respetando `prefers-reduced-motion`.
3. **CA-03 (Barras horizontales y contadores animados hasta su tope en Áreas Prioritarias):** En `StrengthsStatsSection.tsx`, cada fila de gráfica anima sus barras horizontales desde `0` hasta su tope y hace subir sus números (`metric1Value`, `metric2Value` y `bigNumber`) desde `0` hasta su tope numeral con `tabular-nums` y un pulso elástico ("boom") al llegar al tope.
4. **CA-04 (Calidad técnica):** `audit_primereact.py`, `npm run lint` y `npm run build` en `frontend/` con `0` errores.
