# Evidencia de Pruebas — `SDD-2026-038`

## 1. Compuertas Automatizadas Ejecutadas

| Compuerta | Comando ejecutado | Resultado observado |
|---|---|---|
| Auditor PrimeReact Guardian | `py -I .claude/skills/primereact-guardian/scripts/audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| ESLint Frontend | `npm --prefix frontend run lint` | `0 errors, 2 warnings` (avisos preexistentes en `app/layout.tsx` y `kiosco-staff.service.ts`) |
| TypeScript Worker Check | `npm --prefix frontend run worker:check` | `OK` (`0` errores) |
| Compilación Producción Next.js | `npm --prefix frontend run build` | `OK` (`72/72` páginas generadas limpiamente) |

## 2. Verificación de Criterios de Aceptación

- **CA-01 (Apilamiento y orden Z en Ejes de Ejecución):** `PERSONAS` (roja `#C32942`) en `z-30` arriba, `EXCELENCIA` (amarilla/ámbar `#ED7B32`) en `z-20` en medio (debajo de la roja) y `ENTORNO` (verde `#287548`) en `z-10` abajo (debajo de la amarilla), con dimensiones compactas (`max-w-[332px] sm:max-w-[376px]`, `min-h-[224px] sm:min-h-[236px]`) e inclinación asimétrica.
- **CA-02 (Descenso suave al bajar con scroll o pasar cursor/dedo):** `useScroll` + `useSpring` + `onMouseEnter`/`onTouchStart` interpolan `y`, `rotate` y `scale` para que las tarjetas amarilla y verde se deslicen desde detrás de la tarjeta roja conforme el usuario baja por la sección o interactúa con el mazo.
- **CA-03 (Barras horizontales y contadores animados con "boom" al tope):** `AnimatedSectorRow` y `AnimatedNumberBoom` animan las barras horizontales desde `scaleX: 0` hasta su tope con pulso elástico (`[0, 1.06, 0.98, 1]`) y barrido luminoso, mientras los números (`metric1Value`, `metric2Value`, `bigNumber`) suben desde `0` hasta su tope numeral (`tabular-nums`) y ejecutan un pulso elástico (`scale: [1, 1.22, 0.95, 1.06, 1]`) al alcanzar el valor máximo.
