# Estado de Detach
<!-- Se reescribe: 25 líneas y 3000 bytes como máximo. Lo histórico, en git y en el registro de sesiones. -->
Actualizado: 2026-12-25
Plan activo: ninguno. `despliegue-railway` cerrado (T1 a T14 en PASA); PR #17 abierto, espera tu fusión. Ideas en `docs/ideas.md`.
Mergeado: docs/ideas (PR #15), coordinacion-operarios (PR #14), trabajo-sin-conexion (PR #13), ficha-sitio-trabajo-hecho (PR #12), ajustes-api-app-base (PR #10), soporte-app-operario (PR #8 y #9), recibo-tras-cierre (PR #7), guardia-cd-worktrees (PR #6), acelerar-tests (PR #4), robustez-listados (PR #1), PR #2 y #3. Desplegado: nada todavía (lo confirma el usuario).

## Carriles
| Plan | Rama | Worktree | Sesión |
|---|---|---|---|
| — | — | raíz | libre; la raíz queda en `plan/despliegue-railway` hasta fusionar el PR #17 |

## Pendiente inmediato
- En cada entorno, `manage.py migrate`: `visitas.0003` y `0004` (#13) y `productos.0002` y `visitas.0005` (#14). En desarrollo ya están aplicadas.
- Probar en el navegador: Nuevo turno (asignado a otro), ficha del turno (incidencias nuevas), Cargar visita (dosis y lote), ficha del sitio (duplicadas), formulario de producto, y lo de trabajo-sin-conexion (usuario).
- Avisar a `detach-app` (P-trabajo-sin-conexion-14 y #14): `revisado_hoy_por`, `revisado_por_otro`, `duplicada_hoy`, dosis opcional según `dosis_variable`, `ultimo_lote` del catálogo, coordenadas opcionales en revisiones, 429 de `datos-sin-conexion` y `visitas/<pk>/abrir/` (solo `abierta_en`, sin ubicación).
- Plan del método: ids de subtarea con letra (P-coordinacion-operarios-8).
- Fusionar el PR #17 y desplegar con `docs/despliegue.md` (nadie la probó en una instancia real; el paso 6 comprueba `NUM_PROXIES`); después, app móvil (`expo`).
- Avisar a `detach-app`: todo POST de `/api/v1/` puede dar 413 o 411 (P-despliegue-railway-4).
- Borrar la rama local `despliegue-railway-T7-primera-version` (versión descartada de T7).
- GitHub: único remoto `origin`; Claude abre los PR con `gh pr create`. CI con Postgres 16 en cada PR a `main`. Suite de Django: ~1280 tests.

## Esperan tu decisión
- Permisos: `guardia_bash.py` y la lista `deny` no frenan `railway config apply`, que cambia producción (P-despliegue-railway-14).
