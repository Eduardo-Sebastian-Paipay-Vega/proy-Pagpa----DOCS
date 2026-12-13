# Evidencias de Pruebas — `SDD-2026-050`

> Solo resultados observados el 2026-11-27. Build en copia aislada del frontend (junction de `node_modules` retirada al terminar). La copia incluía cambios en curso de otras sesiones, ajenos a este expediente.

## 1. Calidad técnica

| Comando | Resultado |
|---|---|
| `npx eslint modules/landing/components/Home.tsx` | Sin errores ni avisos |
| `npx tsc --noEmit` | Exit 0 |
| `audit_primereact.py frontend` | `0 error(es), 0 aviso(s)` |
| `npx next build` (copia aislada) | `BUILD_OK` |
| `npm run build:vinext` (copia aislada) | Exit 0 |

## 2. Activos servidos (`next start`, CA-01, CA-03)

| Recurso | Antes | Después |
|---|---|---|
| `/patron-andino-linea-fina.webp` | 809 626 B | 285 782 B |
| `/emblema-unsch-grabado.webp` | 621 994 B | 33 306 B |

## 3. Revisión visual

- **Comparación del patrón** (compuesto sobre `#FCFBF9` al 24 %, recorte a escala 1672 px): la variante de 1254 px es casi igual a la original; la de 1003 px es más blanda y se descartó.
- **`/niveles` a 1024 px:** el patrón se ve al tamaño de siempre (`background-size: 563.2px auto`) y con el trazo limpio; el escudo grabado del navbar se ve nítido.

## 4. No verificado

- Portadas de noticias en pantalla: el backend local no devolvió noticias y ese bloque no se vio. El cambio se limita a atributos de `<img>` y pasa lint y `tsc`.
- Pie, intranet y login con el nuevo escudo grabado (no se capturaron).
- Medición en `staging.pagpa.org` tras el despliegue y CI.
