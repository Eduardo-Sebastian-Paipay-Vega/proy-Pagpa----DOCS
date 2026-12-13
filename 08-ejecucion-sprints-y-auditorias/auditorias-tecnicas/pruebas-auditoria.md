# Pruebas de la auditoría en Git

Estas pruebas importan el código real del repositorio. Son la copia versionada de la suite independiente entregada en la carpeta hermana `PROYECTO_TESTS/`.

Después de `npm ci` y `npm run build` en `backend/`, y `npm ci` en `frontend/` y `database/`, ejecutar desde la raíz:

    node --test --test-concurrency=1 tests/auditoria/unitarias/backend/*.test.cjs tests/auditoria/unitarias/frontend/*.test.cjs tests/auditoria/integracion/backend/*.test.cjs tests/auditoria/integracion/database/*.test.cjs

La prueba de base de datos ejecuta la suite existente sobre PGlite. No utiliza datos institucionales.
