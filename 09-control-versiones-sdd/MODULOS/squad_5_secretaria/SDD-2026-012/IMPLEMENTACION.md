# Registro de Implementación — `SDD-2026-012`

## 1. Referencias Git

- **Rama:** `sebas` · **Base:** `f1d89cdf` · **Commit del cambio:** sin commit (pendiente de autorización).
- `LoginForm.tsx`, `PrimeProvider.tsx` y `shared/prime/index.ts` se eliminaron con `git rm` (quedan como borrados en el índice).

## 2. Decisiones

1. **Adaptador dual por recurso.** `SecretariaDataSource` agrupa 13 operaciones; cada panel usa `useSecretariaResource`, que recarga al cambiar de fuente, al pulsar Actualizar o cuando el simulador incrementa `revision`.
2. **Respuesta de `/documents/issue` en snake_case.** Se mapea `token_verificacion`/`hash_sha256`; el nombre del titular se toma de la fila seleccionada porque el backend no lo devuelve.
3. **Emisión en lote secuencial.** Una llamada por estudiante (cada una es una transacción auditada); el modal muestra progreso y el resultado por alumno.
4. **Estados de certificado.** Se añade `RECHAZADO` a los tres estados pedidos (`PENDIENTE`, `APROBADO`, `OBSERVADO`) porque el backend lo admite; `SOLICITADO`/`EN_REVISION` se muestran como `PENDIENTE` con nota "En revisión".
5. **Registro local de verificación (`verification-registry.ts`).** Solo para la simulación: guarda en `localStorage` los documentos simulados para que `/verificar/[token]` los resuelva en otra pestaña. `verification.service.ts` lo consulta en modo simulación y como último recurso si la API falla.
6. **SIAGIE.** CSV con BOM UTF-8 y `;` (abre en Excel es-PE). Validación previa (selección, periodo cerrado, lote duplicado) y posterior (registros sin código SIAGIE, notas vacías).
7. **PrimeReact.** Sin componentes PrimeReact en la app, `PrimeProvider` no tenía efecto; se retiró del layout. Se mantienen `primeicons.css` y `unsch-lara.css` (no son imports de `primereact`) y la dependencia en `package.json`.
8. **Sello gráfico.** `VerificationSeal` es una representación visual (igual que los carnés del Squad 2) y se rotula "no escaneable".

## 3. Corrección durante la verificación

El modal de emisión mostraba "0 estudiantes" durante la animación de cierre de Radix. Ahora conserva los últimos destinos (`useRef`) y reinicia su estado al abrirse.
