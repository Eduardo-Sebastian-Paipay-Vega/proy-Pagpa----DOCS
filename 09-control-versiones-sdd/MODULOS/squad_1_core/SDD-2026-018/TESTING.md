# Pruebas — `SDD-2026-018`

Resultados observados el 2026-11-22 en la rama `sebas` (base `3436f8f1`).

| Prueba | Resultado |
|---|---|
| `grep config:manage` en `frontend/modules` y `frontend/app` | 0 resultados |
| `npm run lint` (frontend) | 0 errores, 1 aviso previo (`app/layout.tsx`, fuentes) |
| `npm run build` (frontend) | OK |
| Navegador, simulador QA, COORDINADOR_ACADEMICO, `/intranet/configuracion/anio-escolar` | Visibles: «Añadir Bimestre / Trimestre», «Cerrar Periodo», «Habilitar nueva sección y aforo». Ocultos: «Aperturar nuevo año lectivo», botón «Activar», «Registrar nueva sede» (los 3 interruptores de sede deshabilitados), «Declarar nuevo día no lectivo», «Guardar Parámetros Institucionales» |
| Navegador, simulador QA, COORDINADOR_ACADEMICO, `/intranet/configuracion/escalas` | Visible «Guardar Propuesta en Estado BORRADOR»; ninguna acción «Aprobar» sobre las 3 escalas en borrador |

**No verificado:** con sesión real del backend (DIRECTIVO, COORDINADOR_ACADEMICO, SECRETARIA) ni un guardado real con respuesta 2xx; queda para la fase F6. Tampoco se recorrieron SUPERADMIN ni DIRECTIVO en el navegador. El auditor de PrimeReact no aplica: los paneles no usan PrimeReact.
