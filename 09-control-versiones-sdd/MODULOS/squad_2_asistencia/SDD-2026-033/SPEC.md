# Especificación del Cambio — `SDD-2026-033`

## 1. Metadatos

| Campo | Valor |
|---|---|
| **ID de Cambio** | `SDD-2026-033` |
| **Versión objetivo / asociada** | `Sin liberar / v0.1.0` (`MINOR`: credenciales para personal y practicantes, fotos en Storage) |
| **Módulo real** | `squad_2_asistencia` (M5 carnés y kiosco) con impacto en `squad_5_secretaria` (verificador público) |
| **Squad / Responsable** | Squad 2 — Matrícula y Asistencia / Agente (Claude Code) a pedido del equipo |
| **RF / CU vinculados** | `RF-26` (carnés QR), `RF-23`/`RF-24` (kiosco), `RF-60` (verificación pública). La credencial de personal y practicantes amplía `RF-26` y se apoya en `RF-28`; no tiene RF propio y requiere aprobación del líder |
| **Rama Git de trabajo** | `sebas` (integración en `dev`) |
| **Fecha** | 2026-11-23 |

## 2. Problema o Necesidad

Auditoría del 2026-11-23 (solo lectura):

1. `CarnesQrPanel.tsx` dibujaba una matriz de 13×13 derivada de los caracteres del token (`buildQrMatrix`). No es un código QR ISO/IEC 18004: ningún lector ni cámara puede leerlo.
2. `frontend/package.json` no tenía ninguna librería de QR ni de exportación de imagen.
3. El proyecto Supabase (`ufhhkm…`) no tiene ningún bucket ni política en `storage`. `personas.foto_url` existe pero ninguna fila la usa. El carné mostraba iniciales en lugar de la fotografía que exige `RF-26`.
4. Solo existían carnés de estudiantes (`carnes_escolares`). Personal y practicantes no tenían credencial ni registro de acceso en portería.
5. El kiosco solo aceptaba el token crudo de 64 caracteres de estudiantes; no distinguía carné revocado de carné inexistente.

## 3. Objetivo y Alcance

**Incluye:**

- QR real (librería `qrcode`, corrección `Q`, zona silenciosa de 4 módulos, negro `#000000` sobre blanco `#FFFFFF`) en pantalla (SVG), en la exportación PNG y en la impresión.
- Contenido del QR: `GPA-{EST|ADM|PRA}-{token de 64 hex}`. El kiosco también acepta el token crudo (carnés ya impresos).
- Tabla `credenciales_institucionales` (personal `ADM` y practicantes `PRA`) y registro `accesos_credencial`.
- Código de verificación público derivado del token (no permite reconstruirlo) en ambas tablas, verificador `GET /api/v1/public/credentials/:codigo` y página `/verificar/credencial/[codigo]`.
- Fotos en Supabase Storage (bucket privado `credenciales-fotos`) subidas por el backend con la clave de servicio; URL firmadas de 1 h para mostrarlas.
- Centro de credenciales con pestañas Estudiantes / Personal / Practicantes, carga de foto desde archivo o cámara, anverso y reverso, descarga PNG, impresión individual y en lote (A4 con guías de corte, tamaño CR80), reemisión y revocación.

**Excluye:**

- Subida directa desde el navegador a Supabase: el acceso `anon`/`authenticated` está cerrado por diseño (`20261122000200_s1_cerrar_acceso_anonimo_supabase.sql`).
- Reconocimiento facial o biometría (prohibido por `limites_y_alcance_proyecto.md`). La cámara solo toma la fotografía.
- Filtros por área, carrera o procedencia: esos datos no existen en el esquema. No se inventan.
- Asistencia formal del personal (`asistencias_docentes`, `RF-32`): el kiosco solo registra el acceso.

## 4. Reglas de negocio

1. Una sola credencial activa por persona y estamento; reemitir revoca la anterior en la misma transacción.
2. La credencial `ADM`/`PRA` vence al cierre del año lectivo activo (o el 31 de diciembre si no hay año activo). El kiosco rechaza credenciales revocadas o vencidas con mensaje explícito.
3. `ADM` exige un rol activo de personal; `PRA` exige el rol `PRACTICANTE`.
4. El QR no contiene DNI ni nombre (Ley N.° 29733). El verificador público muestra solo estado, estamento, vigencia e iniciales del titular.
5. Fotos: JPEG, PNG o WebP, máximo 2 MB, validadas por firma binaria en el backend. El cliente recorta a 400×400 px antes de subir.
6. Si Storage no está configurado o falla, el error se muestra en pantalla; nunca se oculta.

## 5. Criterios de aceptación

- El QR impreso o en pantalla se lee con una cámara y su contenido es `GPA-EST-…`, `GPA-ADM-…` o `GPA-PRA-…`.
- El kiosco registra la asistencia del estudiante o el acceso del personal y practicante, muestra estamento y foto, y rechaza credenciales revocadas o vencidas.
- 0 emojis en carnés, credenciales y kiosco.
- `npm run lint` y `npm run build` del frontend, `npm run build` y `npm test` del backend, y las pruebas de migraciones pasan.
