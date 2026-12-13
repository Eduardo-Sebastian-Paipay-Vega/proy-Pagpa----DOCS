# Plan — SDD-2026-037

1. Verificar el contrato RF-80 y el arranque seguro de claves en `backend/src/core/identity-crypto.ts`.
2. Validar `DOCUMENT_HMAC_KEY` dentro de `computeTemplateHmac` y `templateHmac` antes de firmar, conservando la representación actual de la clave para no invalidar plantillas válidas. Validar el rango de `vigesimalToLiteral` en Express y Worker como ya hace el frontend.
3. Ejecutar las pruebas en `tests/auditoria/`, crear la copia externa en `../PROYECTO_TESTS/unitarias/backend/` y ampliar la paridad del Worker para firmas y valores frontera del motor.
4. Ejecutar `backend npm run lint`, `npm run build` y las suites unitarias; registrar las limitaciones de integración que requieran PostgreSQL y Redis aislados.

Riesgo: una instancia mal configurada ya no emitirá plantillas. Es el fallo seguro esperado y coincide con la validación de arranque del servidor. Reversión sin perder historia: `git revert <commit_del_cambio>` después de confirmar, o `git restore --source 226660f -- backend/src/routes/grades.routes.ts` antes del commit. No hay migración de datos.
