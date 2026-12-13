# Evidencias de Pruebas — `SDD-2026-048`

> Solo resultados observados el 2026-11-27. Builds en copias aisladas del frontend (junctions de `node_modules` retiradas al terminar). Las copias incluían cambios en curso de otra sesión (`SDD-2026-045`), ajenos a este expediente e idénticos en ambas copias.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npx eslint modules/landing/components/HeroSection.tsx` | Sin errores ni avisos |
| `npx tsc --noEmit` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada) | Exit 0 |
| CSS compilado | Contiene `animation-timing-function:cubic-bezier(.22,1,.36,1)` bajo `prefers-reduced-motion: no-preference` |

## 2. HTML del servidor y activo (CA-01, CA-03)

| Comprobación | Base (`HEAD`) | Con P0 |
|---|---|---|
| `opacity:0;transform:translateY(20px)"` en `/` | 1 | 0 |
| `GET /emblema-unsch.webp` | 920 552 B | 20 146 B |
| Estilo calculado del bloque del hero | — | `animation-name: enter`, `opacity: 1` |

## 3. Medición A/B de laboratorio (CA-02)

Mismo equipo y servidor (`next start`), móvil 390×844 DPR 3, Slow 4G, CPU 4×, traza DevTools con recarga. Base = misma copia con `HEAD` de los dos archivos.

| Corrida | LCP | TTFB | Render delay |
|---|---|---|---|
| Base #1 | 7 106 ms | 568 ms | 6 538 ms |
| Base #2 | 8 186 ms | 566 ms | 7 620 ms |
| P0 #1 (curva `ease`, antes de corregir la clase) | 2 419 ms | 571 ms | 1 848 ms |
| P0 #2 (versión final) | 1 506 ms | 566 ms | 940 ms |

CLS 0.00 en las cuatro corridas. No hay datos de campo (CrUX).

## 4. Revisión visual (CA-04)

- Móvil 390×844: badges, título, párrafo y CTAs con el mismo aspecto final; logo del navbar nítido.
- Vista estrecha del panel del navegador: sin cambios de composición.
- Corrección durante la verificación: `motion-safe:ease-[cubic-bezier(...)]` no se generó y la animación usaba `ease`; se sustituyó por `motion-safe:[animation-timing-function:...]` y se recompiló.

## 5. No verificado

- Medición sobre el Worker de Cloudflare (`staging.pagpa.org`) tras el despliegue; los valores de la sección 3 son de `next start` local y no se comparan con los 10 052 ms de staging.
- Escritorio ancho y emulación de `prefers-reduced-motion: reduce` (la animación queda dentro de `motion-safe:`).
- CI en GitHub Actions.
