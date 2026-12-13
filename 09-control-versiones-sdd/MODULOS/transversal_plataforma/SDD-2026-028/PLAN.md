# Plan — `SDD-2026-028`

## Enfoque

1. Revisar el arnés de integración existente. No sirve tal cual: crea instituciones nuevas, y en Supabase quedarían para siempre en la auditoría.
2. Decisiones del líder (2026-11-23):
   - servidor RESP mínimo dentro de la prueba en lugar de instalar Redis;
   - se acepta el rastro inmutable de auditoría.
3. Prueba E2E en la institución existente:
   - 2 usuarios temporales (SUPERADMIN y SECRETARIA) con claves aleatorias que nunca se imprimen;
   - un manifiesto con cada id creado.
4. Evitar efectos externos:
   - comunicado sin publicar;
   - verificar que no hay apoderados activos que notificar;
   - fecha de asistencia fuera de los datos existentes.
5. Limpieza con el rol dueño en una transacción, porque `sms_app` no tiene `DELETE`. Luego comparar con la línea base.
6. Corregir lo que la prueba revele en el camino crítico (login) y volver a ejecutar la suite completa.

## Riesgos

| Riesgo | Mitigación |
|---|---|
| Notificar a apoderados reales | 0 apoderados activos en la institución (verificado); el comunicado queda sin publicar |
| Datos de prueba olvidados | Manifiesto escrito tras cada alta; borrado por id con filtros extra (`username LIKE 'e2e\_%'`, correo `@example.invalid`); comparación de conteos |
| Enumeración de cuentas por tiempo al separar la búsqueda de la clave | Sin cuenta se compara contra un hash bcrypt ficticio del mismo costo |

## Reversión segura

`git revert` del commit. No hay cambios de esquema.
