# Evidencias de Pruebas — `SDD-2026-056`

> Solo resultados observados el 2026-11-27. Builds en copias aisladas del frontend (junctions de `node_modules` retiradas al terminar). Las copias incluían cambios en curso de otras sesiones, ajenos a este expediente e idénticos en base y cambio.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npx eslint` sobre los 13 archivos del cambio | Sin errores ni avisos |
| `npx tsc --noEmit` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada, versión final) | `BUILD_OK` |
| `npm run build:vinext` (copias base, síncrona y diferida) | Exit 0 |
| `seo-cli.mjs auditar --strict` | 89/100, 0 errores bloqueantes, 0 avisos |
| `<motion.` en `frontend/` | 0 coincidencias |

## 2. JS cargado de inicio (CA-01)

Suma de los scripts referenciados en el HTML, servidos por `vite preview` (runtime de vinext). Brotli calculado en local con `zlib` (calidad 11), así que no coincide exactamente con lo que sirve Cloudflare.

| Ruta | Base | Síncrona (`features={domAnimation}`) | Diferida (elegida) |
|---|---|---|---|
| `/` | 71 scripts · 910 807 B · 258 554 B br | 76 · 867 215 B · 250 773 B br | 73 · 828 477 B · 236 701 B br |
| `/niveles` | 53 · 830 079 B · 231 993 B br | — | 55 · 747 475 B · 210 071 B br |
| `/noticias` | 54 · 820 457 B · 228 895 B br | — | 56 · 738 127 B · 207 080 B br |

- En `/`, la variante diferida carga de inicio 82 330 B menos sin comprimir (−9,0 %) y 21 853 B menos en Brotli (−8,5 %).
- Las funciones de animación quedan en un chunk aparte de 38 912 B (13 468 B br) que se descarga después de hidratar.
- La base local coincide con staging: el chunk de `framer-motion` pesa 131 445 B en ambos y `/` suma 910 807 B frente a 910 699 B.

`next build` (First Load JS, gzip):

| Ruta | Base | Cambio |
|---|---|---|
| `/` | 210 kB | 184 kB |
| `/admision` | 175 kB | 145 kB |
| `/niveles` | 176 kB | 146 kB |
| `/noticias` | 173 kB | 143 kB |
| `/verificar` | 189 kB | 159 kB |

## 3. Hilo principal (no concluyente)

Playwright, móvil 390×844, CPU 4× (CDP), caché desactivada, API simulada, suma de long tasks por encima de 50 ms durante la carga y 5–6 s después.

| Ronda | Base | Síncrona | Diferida |
|---|---|---|---|
| 1 (8 corridas alternas, mediana) | 1 842 ms | — | 2 304 ms |
| 2 (9 corridas rotadas, mediana) | 2 843 ms | 2 005 ms | 1 133 ms |
| 2, solo los primeros 4 s (mediana) | 435 ms | 475 ms | 384 ms |

Las corridas individuales van de ~400 a ~4 000 ms en las tres variantes y las dos rondas dan direcciones opuestas: con este equipo no se puede atribuir una mejora ni un empeoramiento del tiempo de bloqueo. LCP: medianas entre 1 018 y 2 172 ms en todas las variantes, también dentro del ruido.

## 4. Revisión visual (CA-02, CA-03)

- Altura de `/` idéntica en base y cambio: 12 168 px (escritorio 1440×900) y 16 281 px (móvil con `prefers-reduced-motion: reduce`).
- 10 capturas en 5 posiciones de scroll (escritorio y móvil con movimiento reducido): 0,00 % de píxeles distintos entre base y cambio.
- 70 elementos con `transform` en ambas tras recorrer la página. Las 16 barras de `StrengthsStatsSection` que quedan con `opacity: 0` fuera de pantalla son iguales en la base (`useInView` con `once: false`).
- Con movimiento reducido no queda ningún elemento oculto en pantalla en las 5 posiciones.
- `/noticias` (`AnimatePresence`), `/verificar` (`SectionContainer`), `/niveles` y `/admision`: sin errores de consola y sin elementos ocultos en pantalla.

## 5. No verificado

- Medición en `staging.pagpa.org` tras el despliegue y CI.
- Rutas `/proyecto/*` con `DeviceMockups.tsx` de `SDD-2026-053` (otra sesión, sin confirmar): no estaba en la copia base.
- Navegadores distintos de Chromium.
