# Evidencias de Pruebas — `SDD-2026-055`

> Solo resultados observados el 2026-11-27. Build en copia aislada del frontend (junction de `node_modules` retirada al terminar). La copia incluía cambios en curso de otras sesiones y de `SDD-2026-054`, ajenos a este expediente.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npx eslint "app/(landing)/page.tsx"` | Sin errores ni avisos |
| `npx tsc --noEmit` | Exit 0 |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada) | Exit 0 |

## 2. Comprobación en el navegador (CA-01, CA-02)

Escritorio 1440×900, tras recorrer la página y situarse a 2 500 px de scroll.

| Comprobación | Antes (`staging.pagpa.org`) | Después (`vite preview` local) |
|---|---|---|
| Fondo del contenedor de la portada | `rgb(255, 255, 255)` | `rgba(0, 0, 0, 0)` |
| Elemento opaco sobre el patrón (punto x=40, mitad de la vista) | `DIV.bbd-page bg-transparent` | Ninguno |
| Opacidad del patrón | 0,24 | 0,24 |
| Altura de `/` | 12 168 px | 12 168 px |
| `html:has(.bbd-page)` | Sí | Sí |

Captura del después: el patrón se ve detrás de «Nuestros 4 impulsores estratégicos» y de las tarjetas.

## 3. No verificado

- Medición en `staging.pagpa.org` tras el despliegue y CI.
- Móvil y modo oscuro del sistema.
