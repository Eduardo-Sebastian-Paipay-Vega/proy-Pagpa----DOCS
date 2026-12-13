# Plan — `SDD-2026-034`

- **Cambio:** `renew()` guarda la promesa en curso en un `useRef` y la devuelve a cualquier llamada que llegue mientras no termine; al terminar (éxito o error) se limpia.
- **Dependencias:** ninguna; no cambia contratos ni backend.
- **Riesgos que siguen abiertos:**
  - Si la página se recarga mientras una renovación está en curso, el backend ya rotó el token pero el navegador puede no guardar la cookie nueva; la carga siguiente envía el token viejo y la sesión se revoca. Se observó una vez (14:48:32 UTC) tras 10 recargas correctas.
  - Dos pestañas que renuevan a la vez tienen el mismo problema.
  - Ambos casos se resuelven en el backend (p. ej., aceptar el token anterior durante unos segundos tras la rotación). Es un cambio de seguridad que requiere decisión del Squad 1; no se hizo.
- **Reversión:** `git revert <commit_SDD-2026-034>`.
