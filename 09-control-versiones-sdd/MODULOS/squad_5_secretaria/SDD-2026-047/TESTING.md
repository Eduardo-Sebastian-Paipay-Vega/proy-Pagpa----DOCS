# Evidencias de Pruebas — `SDD-2026-047`

> Solo resultados observados el 2026-11-27 tras la edición final. Build y servidor en copia aislada del frontend (junction de `node_modules` retirada al terminar); la copia incluía cambios en curso de otra sesión (`SDD-2026-045`), ajenos a este expediente.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npx eslint modules/landing/components/Footer.tsx` | Sin errores ni avisos |
| `npx tsc --noEmit` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada) | Exit 0 |
| `node --test tests/seo/seo.test.mjs` (`SEO_BASE_URL` al build) | `13 pass / 0 fail` |

## 2. Lighthouse móvil `/contacto` (CA-01, CA-04)

Accesibilidad **100**, Buenas prácticas **100**, SEO **100**; 0 auditorías fallidas (incluye `color-contrast`).

## 3. Revisión visual (CA-01, CA-02, CA-03)

- **Escritorio 1920×862:** tarjeta marfil sobre la franja guinda; contacto, iconos y botones legibles; «Habla con nuestro equipo» con borde sutil; escudo UNSCH + «SAN CRISTÓBAL» y escudo + «Guamán Poma»; lema «FORJANDO NUESTRO PROPIO FUTURO» en guinda apoyado en la barra de créditos.
- **Móvil 375×812:** columnas apiladas; barra de créditos en tres líneas sin partir «IS-480 (2026-II)».
- **Iteraciones detectadas y corregidas durante la verificación:**
  - El `gap` del contenedor flex separaba el lema de la barra (≈100 px): se agruparon en un mismo bloque.
  - En móvil la barra tapaba media línea de «PROPIO FUTURO» por el margen negativo `-mb-3`: se retiró.
  - `prettier` reformateó líneas no relacionadas (comillas de imports, salto de párrafo): se revirtieron para mantener el diff acotado.

## 4. No verificado

- Paso de CI en GitHub Actions y despliegue a `staging.pagpa.org` tras el push.
