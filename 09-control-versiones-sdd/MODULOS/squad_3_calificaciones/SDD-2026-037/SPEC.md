# SDD-2026-037 — Firma segura de plantillas Excel

| Campo | Valor |
|---|---|
| Versión | Sin liberar (PATCH) |
| Módulo | `squad_3_calificaciones` |
| Requisitos | RF-46, RF-80; RNF-17; CU-NOT-11, CU-NOT-13 |
| Rama y base | `criterio-zapata`, `226660f` |
| Fecha | 2026-11-26 |
| Estado | Verificado |

## Problema

`backend/src/routes/grades.routes.ts` firmaba la plantilla de importación Excel con `default_unsch_hmac_key_2026` cuando faltaba `DOCUMENT_HMAC_KEY`. Esa clave está publicada en el código y permite producir firmas reproducibles fuera del sistema. El resto del backend exige una clave hexadecimal de 32 bytes. Además, el motor CNEB devolvía `C` para entradas no finitas o fuera de 0–20 si se usaba directamente; el frontend ya rechazaba esos valores.

## Objetivo y alcance

Hacer que `computeTemplateHmac` y `templateHmac` rechacen claves ausentes o mal formadas y conserven el algoritmo existente para las claves válidas. Hacer que `vigesimalToLiteral` rechace entradas no finitas y fuera de escala en Express y en el Worker de Cloudflare que sirve la página actual. Se agregan pruebas de regresión en `tests/auditoria/`, una copia de entrega independiente que importa el código real y pruebas de paridad del Worker. No se cambian rutas HTTP, esquema SQL ni el formato de las plantillas.

## Criterios de aceptación

1. Una clave válida mantiene la firma determinista y contextual.
2. Una clave ausente o inválida produce un error explícito, sin firma por defecto.
3. El motor CNEB acepta los límites 0 y 20 y rechaza `NaN`, infinitos y valores fuera de escala.
4. Compilación, lint y pruebas aplicables se ejecutan y se documentan con resultados reales.
