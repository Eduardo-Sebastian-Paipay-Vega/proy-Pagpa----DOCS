# Implementación — SDD-2026-037

Trabajo iniciado en `criterio-zapata` desde `226660f`, integrado en `dev` por `74b17b6` y ampliado sobre esa base; sin release publicado.

- `backend/src/routes/grades.routes.ts`: validación estricta de `DOCUMENT_HMAC_KEY` antes de firmar plantillas Excel y rechazo de notas no finitas/fuera de escala en el motor CNEB.
- `backend/src/worker/core/crypto.ts` y `backend/src/worker/routes/grades.ts`: la misma validación para el backend Cloudflare activo.
- `tests/auditoria/`: suite versionada que importa el código original.
- `database/tests/worker-parity-suite.test.mjs`: regresión de clave débil y notas fuera de escala en el Worker; entrada esbuild portable en Windows.
- `database/tests/d1-workflows-ops-and-mail.test.mjs`: entrada esbuild portable en Windows, necesaria para ejecutar la suite completa en este entorno.
- `../PROYECTO_TESTS/`: copia independiente de entrega con reporte de cobertura, incluida en el ZIP local.
- `../DOCUMENTACION_AUDITORIA/`: hallazgos, correcciones y resultados observados, entregados en el ZIP final.

No cambió el contrato HTTP, la persistencia ni la firma de plantillas generadas con una clave válida. Las carpetas hermanas no pertenecen al árbol de Git de este repositorio. Reversión sin reescribir historia: `git revert <commit_del_cambio>` tras confirmar.
