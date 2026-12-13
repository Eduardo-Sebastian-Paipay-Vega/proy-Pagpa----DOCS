# Estrategia de Calidad y Pruebas (Engineering QA)

- **Fecha:** 2026-12-13
- **Runners detectados:** Por definir
- **Scripts de prueba:** Por definir

## 1. Pirámide de Pruebas
1. **Unitarias:** Lógica de dominio pura y validadores.
2. **Integración:** Servicios + base de datos / transacciones reales, idempotencia y RBAC.
3. **Contrato:** Validación de endpoints contra `routes-map.json`.
4. **E2E:** Flujos críticos de usuario sin mocks falsos.

## 2. Regla Verification-Before-Completion
- Ejecutar `autopilot qa auditar --strict` antes de cerrar cualquier tarea.
- Prohibido commitear `.only`, tests sin aserciones o aserciones tautológicas (`expect(true).toBe(true)`).
- Adjuntar salida real de pruebas en el PR o ficha `CHG-XXXX`.
