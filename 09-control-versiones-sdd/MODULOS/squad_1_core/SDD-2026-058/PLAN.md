# Plan — `SDD-2026-058`

1. Retirar `dniApoderado`/`dniEstudiante` del esquema zod, de los valores por defecto y del JSX de `SelfServiceView.tsx`.
2. Ajustar la etiqueta, el placeholder y la longitud mínima (32) del token en el flujo `guardian`.
3. Retirar `buildVerificationCode`, `copiedCode`, `handleCopyCode` y `activeFlowCode` de `GuardiansManagementPanel.tsx`; reescribir los pasos 1 y 2 y el aviso posterior a crear el vínculo.
4. Actualizar la matriz de visiones.
5. Verificar con el auditor PrimeReact, `npm run lint` y `npm run build`.

- **Dependencias:** ninguna. El contrato `/guardians/activate` y `/guardians/invitations` no cambia.
- **Riesgos:** bajos. Solo cambian la interfaz y los textos.
- **Reversión:** `git restore --source 30a543cf -- frontend/modules/squads/squad_1_core/components/SelfServiceView.tsx frontend/modules/squads/squad_1_core/components/GuardiansManagementPanel.tsx docs/MATRIZ_VISIONES_POR_RUTA.md`
