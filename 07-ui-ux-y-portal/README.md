> [← Volver al Portal Maestro](../README.md)

# 07 — UI/UX, Tokens de Diseño y Portal Web

Guía y directivas frontend Next.js/React, tokens de diseño, matriz de visiones por ruta, planeación de pantallas y sidebar, y auditoría visual/fotográfica del portal.

---

## Contenido del Dominio

| Documento / Archivo | Ruta estandarizada |
|---|---|
| `assets-manifest.md` | [`auditoria-visual-landing/assets-manifest.md`](auditoria-visual-landing/assets-manifest.md) |
| `photos.md` | [`auditoria-visual-landing/photos.md`](auditoria-visual-landing/photos.md) |
| `reference-audit.md` | [`auditoria-visual-landing/reference-audit.md`](auditoria-visual-landing/reference-audit.md) |
| `visual-comparison.md` | [`auditoria-visual-landing/visual-comparison.md`](auditoria-visual-landing/visual-comparison.md) |
| `design-tokens.json` | [`design-tokens.json`](design-tokens.json) |
| `directivas-ui-frontend.md` | [`directivas-ui-frontend.md`](directivas-ui-frontend.md) |
| `design-tokens-generated.css` | [`diseno-y-tokens/design-tokens-generated.css`](diseno-y-tokens/design-tokens-generated.css) |
| `design-tokens.json` | [`diseno-y-tokens/design-tokens.json`](diseno-y-tokens/design-tokens.json) |
| `design-tokens.md` | [`diseno-y-tokens/design-tokens.md`](diseno-y-tokens/design-tokens.md) |
| `tokens-diseno.md` | [`diseno-y-tokens/tokens-diseno.md`](diseno-y-tokens/tokens-diseno.md) |
| `00-indice-pantallas.md` | [`especificacion-pantallas-sdd/00-indice-pantallas.md`](especificacion-pantallas-sdd/00-indice-pantallas.md) |
| `activar-apoderado.md` | [`especificacion-pantallas-sdd/modulos/activar-apoderado.md`](especificacion-pantallas-sdd/modulos/activar-apoderado.md) |
| `activar-cuenta.md` | [`especificacion-pantallas-sdd/modulos/activar-cuenta.md`](especificacion-pantallas-sdd/modulos/activar-cuenta.md) |
| `administracion.md` | [`especificacion-pantallas-sdd/modulos/administracion.md`](especificacion-pantallas-sdd/modulos/administracion.md) |
| `analitica.md` | [`especificacion-pantallas-sdd/modulos/analitica.md`](especificacion-pantallas-sdd/modulos/analitica.md) |
| `asistencia.md` | [`especificacion-pantallas-sdd/modulos/asistencia.md`](especificacion-pantallas-sdd/modulos/asistencia.md) |
| `auditoria.md` | [`especificacion-pantallas-sdd/modulos/auditoria.md`](especificacion-pantallas-sdd/modulos/auditoria.md) |
| `autenticacion.md` | [`especificacion-pantallas-sdd/modulos/autenticacion.md`](especificacion-pantallas-sdd/modulos/autenticacion.md) |
| `calificaciones.md` | [`especificacion-pantallas-sdd/modulos/calificaciones.md`](especificacion-pantallas-sdd/modulos/calificaciones.md) |
| `citas.md` | [`especificacion-pantallas-sdd/modulos/citas.md`](especificacion-pantallas-sdd/modulos/citas.md) |
| `configuracion.md` | [`especificacion-pantallas-sdd/modulos/configuracion.md`](especificacion-pantallas-sdd/modulos/configuracion.md) |
| `docentes.md` | [`especificacion-pantallas-sdd/modulos/docentes.md`](especificacion-pantallas-sdd/modulos/docentes.md) |
| `horarios.md` | [`especificacion-pantallas-sdd/modulos/horarios.md`](especificacion-pantallas-sdd/modulos/horarios.md) |
| `intranet.md` | [`especificacion-pantallas-sdd/modulos/intranet.md`](especificacion-pantallas-sdd/modulos/intranet.md) |
| `kiosco.md` | [`especificacion-pantallas-sdd/modulos/kiosco.md`](especificacion-pantallas-sdd/modulos/kiosco.md) |
| `libretas.md` | [`especificacion-pantallas-sdd/modulos/libretas.md`](especificacion-pantallas-sdd/modulos/libretas.md) |
| `matricula.md` | [`especificacion-pantallas-sdd/modulos/matricula.md`](especificacion-pantallas-sdd/modulos/matricula.md) |
| `mis-calificaciones.md` | [`especificacion-pantallas-sdd/modulos/mis-calificaciones.md`](especificacion-pantallas-sdd/modulos/mis-calificaciones.md) |
| `notificaciones.md` | [`especificacion-pantallas-sdd/modulos/notificaciones.md`](especificacion-pantallas-sdd/modulos/notificaciones.md) |
| `perfil.md` | [`especificacion-pantallas-sdd/modulos/perfil.md`](especificacion-pantallas-sdd/modulos/perfil.md) |
| `portal-publico.md` | [`especificacion-pantallas-sdd/modulos/portal-publico.md`](especificacion-pantallas-sdd/modulos/portal-publico.md) |
| `practicantes.md` | [`especificacion-pantallas-sdd/modulos/practicantes.md`](especificacion-pantallas-sdd/modulos/practicantes.md) |
| `recuperar-clave.md` | [`especificacion-pantallas-sdd/modulos/recuperar-clave.md`](especificacion-pantallas-sdd/modulos/recuperar-clave.md) |
| `restablecer-clave.md` | [`especificacion-pantallas-sdd/modulos/restablecer-clave.md`](especificacion-pantallas-sdd/modulos/restablecer-clave.md) |
| `secretaria.md` | [`especificacion-pantallas-sdd/modulos/secretaria.md`](especificacion-pantallas-sdd/modulos/secretaria.md) |
| `sistema-errores.md` | [`especificacion-pantallas-sdd/modulos/sistema-errores.md`](especificacion-pantallas-sdd/modulos/sistema-errores.md) |
| `turnstile.md` | [`especificacion-pantallas-sdd/modulos/turnstile.md`](especificacion-pantallas-sdd/modulos/turnstile.md) |
| `usuarios.md` | [`especificacion-pantallas-sdd/modulos/usuarios.md`](especificacion-pantallas-sdd/modulos/usuarios.md) |
| `screens-spec.json` | [`especificacion-pantallas-sdd/screens-spec.json`](especificacion-pantallas-sdd/screens-spec.json) |
| `guia-frontend.md` | [`guia-frontend.md`](guia-frontend.md) |
| `matriz-visiones-por-ruta.md` | [`matriz-visiones-por-ruta.md`](matriz-visiones-por-ruta.md) |
| `plan-implementacion-rbac-sidebar.md` | [`planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md`](planeacion-pantallas-y-sidebar/plan-implementacion-rbac-sidebar.md) |
| `plan.md` | [`planeacion-pantallas-y-sidebar/plan.md`](planeacion-pantallas-y-sidebar/plan.md) |
