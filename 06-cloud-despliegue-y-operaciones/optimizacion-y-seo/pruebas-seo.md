# Pruebas SEO (`tests/seo/`)

Regresión de indexabilidad y metadatos del portal público (expedientes `SDD-2026-042` a `SDD-2026-044`).

## Qué valida

- Páginas públicas (`/`, `/niveles`, `/admision`, `/servicios`, `/por-que-elegirnos`, `/noticias`, `/testimonios`, `/contacto`): 200, título y descripción únicos, canonical y `og:url` absolutos al dominio canónico, `og:image`, `twitter:card`, sin `noindex`, JSON-LD `EducationalOrganization` válido y sin hoja externa de Google Fonts.
- Rutas privadas y con datos personales (intranet, kiosco, autoservicio, verificador, Mesa de Partes): `noindex`, sin canonical; `no-referrer` en rutas con token; `/login` en `noindex, follow`.
- `robots.txt`, `sitemap.xml` (sin rutas privadas), `manifest.webmanifest` y `favicon.ico`, con iconos cuadrados (`SDD-2026-046`).
- 404 real con `noindex` y ausencia de soft-404 en noticias inexistentes.

No valida las cabeceras del Worker de Cloudflare (`X-Robots-Tag`, 301 `www`): esas pruebas requieren `vite preview` o el entorno desplegado (ver `SDD-2026-043/TESTING.md`).

## Ejecutar

```bash
cd frontend && npm run build && cd ..
node --test tests/seo/seo.test.mjs
```

- Levanta `next start` sobre `frontend/.next` en un puerto libre y lo cierra al terminar.
- `SEO_BASE_URL=http://localhost:3000` usa un servidor ya levantado.
- `SEO_SITE_URL` cambia el dominio canónico esperado (por defecto `https://pagpa.org`).
- `SEO_FRONTEND_DIR` apunta a otra copia del frontend.

En CI se ejecuta en el job `frontend` tras `npm run build` (`.github/workflows/ci.yml`).
