# Plan — `SDD-2026-023`

## Estrategia

1. **Servicios públicos:** sin `catch → MOCK_*` ni listas de relleno; la rama mock exige `mode === 'mock' && MOCKS_ALLOWED`. Datos ausentes → `NOT_AVAILABLE` (`modules/shared/display.ts`).
2. **Calendario cívico:** sin endpoint público; en modo real `eventosCivicos: []` con `eventosCivicosDisponibles: false` (reemplaza `fromFallback`).
3. **Seguimiento de expedientes:** solo el `404` es "no encontrado"; cualquier otro error se propaga y la vista lo muestra. La caché del navegador queda solo para el simulador.
4. **Comprobante:** se muestra y copia `codigoSeguimiento`, que es la clave de `GET /public/mesa-partes/track/:codigo` (`backend/src/routes/portal.routes.ts`).
5. **Formulario de `/contacto`:** no está conectado al backend; en modo real se reemplaza por un enlace a `/tramites/consulta?tab=submit` (envío real vía `POST /public/mesa-partes/submit`). No se inventa el mapeo de sus campos al contrato del backend.
6. **Atajos de demostración:** condicionados a `mode === 'mock'`.

## Riesgos

- Sin publicaciones reales, el portal se ve vacío; es el comportamiento esperado.
- El calendario cívico queda sin contenido hasta que exista un endpoint público.

## Pruebas previstas

`tsc`, `npm run lint`, `npm run build`, auditor PrimeReact, `scan-mocks.mjs` y Chaos Test con backend apagado en las páginas públicas.

## Reversión

`git revert <commit_SDD-2026-023>`; sin cambios de backend ni migraciones.
