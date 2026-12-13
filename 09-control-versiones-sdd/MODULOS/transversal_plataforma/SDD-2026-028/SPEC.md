# Especificación del Cambio — `SDD-2026-028`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-028` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`PATCH`: corrección de seguridad y prueba nueva) |
| **Módulo real** | `transversal_plataforma` (toca `backend/src/services/auth.service.ts` del Squad 1, pruebas y documentación de BD) |
| **Squad / Responsable** | Squad 1 y transversal / Agente (Claude Code) a pedido del líder |
| **RF / RNF / CU vinculados** | `RF-01`, `RF-02` (CU-SEG-01, 02); recorridos E2E de `RF-10`, `RF-22`, `RF-25`, `RF-36`, `RF-38`, `RF-46`, `RF-48`, `RF-69` |
| **Rama Git de trabajo** | `sebas` |
| **Fecha de creación** | `2026-11-23` |
| **Estado** | `Verificado` (ver `TESTING.md`) |
| **Registro urgente posterior** | `No` |
| **Origen** | Plan de preparación para producción del 2026-11-22 — **Fase 4** (E2E contra Supabase y documentación de BD) |

## 2. Problema o Necesidad

1. **Sin prueba de punta a punta:** ningún RF "Hecho" se había probado contra la BD real. Faltaba un recorrido HTTP → backend → Supabase → relectura.
2. **Login lento y explotable (hallado por el E2E):** la consulta de `AuthService.login` comparaba la clave con `crypt()` (bcrypt costo 12) en el mismo filtro que el identificador. El plan de PostgreSQL lo evaluaba sobre todas las cuentas activas de la institución (~1 015):
   - una clave incorrecta tardaba **80 s**;
   - un login correcto tardaba **6,5 s**.

   Cualquiera podía ocupar la BD 80 s por intento: hasta 5 intentos por clave de rate limit, y las claves de identificador e IP son libres.
3. **Redis obligatorio:** sin Redis el backend responde 503 a toda petición autenticada, y el entorno de Supabase no tiene uno.
4. **Simulación en ruta productiva (hallazgo, no corregido aquí):** `POST /portal/news` con `compartirFacebook` inventa un `facebook_post_id` y marca la publicación como hecha sin integración real (RF-85).

## 3. Objetivo y Alcance

- **Objetivo:** probar de punta a punta los flujos principales contra Supabase sin dejar datos de prueba, y corregir lo que la prueba revele en el camino crítico.
- **Dentro del alcance:**
  - prueba `backend/tests/e2e/supabase-roundtrip.cjs` con el script `npm run test:e2e:supabase`;
  - corrección del login;
  - documentación de BD y matriz RF.
- **Fuera del alcance:**
  - integrar Facebook (RF-85) o retirar la simulación de `POST /portal/news`: requiere decisión del Squad 5;
  - aprovisionar Redis para el despliegue: requiere decisión de infraestructura.

## 4. Criterios de aceptación

1. La prueba E2E crea sus usuarios y datos y los relee desde la BD real.
2. Además verifica:
   - el permiso `reports:read`;
   - la exclusión de días no lectivos;
   - el bloqueo optimista de notas;
   - la justificación de asistencia;
   - el cierre de sesión.
3. Tras la limpieza, todos los conteos vuelven a la línea base. Solo queda el rastro inmutable de auditoría, aceptado por el líder.
4. Login correcto y fallido en ~1 s. Una cuenta inexistente sigue costando un bcrypt (hash ficticio), para no revelar si existe.
5. `build` y `test` del backend correctos.
