# Plan: despliegue en Railway y dos ajustes del panel

- **slug**: `despliegue-railway`
- **fecha**: 2026-12-14
- **objetivo**: el usuario puede desplegar Detach en Railway con Postgres siguiendo una guía paso a paso, sin configuraciones inseguras posibles y sin pendientes `despliegue` importantes abiertos; en el panel, Turnos filtra por "Atrasado" y el formulario de producto muestra la dosis habitual en un solo renglón.
- **fuera de alcance**: ejecutar comandos contra Railway o una base de producción; almacenamiento de objetos (S3); datos de demo en la instancia alojada; cambios de modelo o migraciones por los ajustes del panel ("atrasado" no pasa a ser un estado guardado); certificado, app móvil y pendientes `expo`, `empresa` o `despues`; cambios del contrato de `/api/v1/`.
- **áreas**: panel | api | infraestructura
- **ruta**: completo
- **seguridad**: sí. Toca el ingreso (límites por IP y por usuario, claves de caché), los settings de producción (proxies, hosts, orígenes CSRF, caché compartida), el tope de cuerpo de los POST con archivos y de los logins, la cabecera de caché de la API y el filtro de datos personales del logging. Corre `auditor-seguridad`.

## Contexto mínimo

- **Límites**: `apps/accounts/limites.py` arma las claves con `hashlib.sha256` sin sal (:38-68), `_grupo_de_ip` (:42) no desmapea `::ffff:a.b.c.d` y los baldes hacen get → append → set (no atómico). `IpDelClienteMixin.get_ident` (`apps/api/views.py:39`) usa la IP cruda para `ThrottleToken` (:46) y `ThrottleRenovacion` (:52). `ThrottleDatosSinConexion` (`apps/sitios/api_views.py:307`) y el turno de Nominatim (`apps/sitios/geocodificacion.py:168`) usan la caché `default`: con una `default` compartida quedan compartidos sin tocar su código. Hoy no hay `CACHES` (LocMem, un cupo por proceso).
- **Settings**: `leer_num_proxies` (`config/settings/base.py:16-29`) acepta 0 y dígitos no ASCII, y el valor se copia a `REST_FRAMEWORK["NUM_PROXIES"]` (:246). `prod.py` solo exige `ALLOWED_HOSTS` y `SITE_URL` no vacías; `dev.py:13` aborta solo con `RAILWAY_ENVIRONMENT`. `DATA_UPLOAD_MAX_NUMBER_FILES = 12` ya está (`base.py:227`), con un comentario que dice `MAX_FOTOS (10)` cuando vale 2 (`apps/visitas/services.py:33`). Los tests de settings arrancan un subproceso con variables de entorno (`config/tests/test_settings.py:33`).
- **Subidas**: fotos de 8 MB (`apps/visitas/serializers.py:17`), plano de 20 MB y `TIEMPO_MAXIMO_PDF` de 15 s (`apps/sitios/planos.py:15,18`). Los logins (`apps/panel/views.py:73`, `config/admin.py:20`) parsean multipart en `CsrfViewMiddleware` sin tope.
- **API**: `Cache-Control: no-store` está a mano en 4 vistas; la API se monta en `config/urls.py:9`.
- **Atrasado**: duplicado en Python (`ListadoVisitas.agrupar`, `apps/visitas/panel_views.py:167`) y en SQL (`apps/sitios/panel_views.py:257`). El filtro de estado ofrece `Visita.Estado.choices` (`panel_views.py:200`, validado en :137).
- **Producto**: el formulario usa el parcial genérico `templates/panel/partials/formulario.html`; los errores de `Producto.clean` (`apps/productos/models.py:78-88`) son de campo (`unidad_dosis_habitual` y `dosis_habitual`).
- **Decisiones del usuario (2026-12-14)**: cron horario de `cerrar_visitas_abiertas` (P-trabajo-sin-conexion-17), reserva atómica de los baldes en este plan (P-limites-ingreso-5) y gunicorn con 2 workers.
- **Pendientes**: `pendientes.py` suma etiquetas y no las quita; para 0 importantes con `despliegue`, los 11 se cierran con `cierra:`; los menores que quedan reciben además `etiqueta: … → despues`.

## Olas

| Ola | Subtareas | Apps (migraciones) |
|---|---|---|
| 1 | T1, T2, T3, T4, T5, T6 (integración) | ninguna |
| 2 | T7, T8, T13 (después de integrar T7), T9 (integración), T10 (settings, principal) | ninguna |
| 3 | T11, T14 (correcciones del cierre), T12 (integración y cierre) | ninguna |

`config/settings/` es del principal: solo lo escriben T6 (middlewares) y T10 (validadores, `CACHES`, `NUM_PROXIES`, `dev.py`), que son del principal y van después de la integración de su ola. T7 entrega los validadores puros en `config/entorno.py`. T8 parte del resultado de CI contra Postgres que deja T6. T11 depende de `VARIABLES_OBLIGATORIAS_PROD` de T7 y del cableado de T10.

## Subtareas

### T1 — Límites de ingreso para caché compartida y chequeo de usuarios demo

- **Ola**: 1
- **Depende de**: —
- **Puede tocar**: `apps/accounts/limites.py`, `apps/accounts/red.py`, `apps/accounts/checks.py`, `apps/accounts/apps.py`, `apps/accounts/tests/test_limites.py`, `apps/accounts/tests/test_limites_despliegue.py`, `apps/accounts/tests/test_checks_demo.py`, `apps/api/views.py`, `apps/api/tests/test_limites_despliegue.py`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/`, `apps/sitios/`, `apps/visitas/`, `apps/panel/`, migraciones
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 650 líneas agregadas
- **Qué hacer**:
  - `_grupo_de_ip` pasa a ser la función pública `grupo_de_ip`: desmapea `ipv4_mapped` antes de agrupar (IPv4 sola; IPv6 por /64). `IpDelClienteMixin.get_ident` devuelve `grupo_de_ip(ip_del_cliente(request))`, lo que cubre `ThrottleToken` y `ThrottleRenovacion`.
  - Las claves de caché de los baldes se arman con `django.utils.crypto.salted_hmac` (sal propia, sin SHA-256 crudo).
  - Reserva atómica: `cache.incr` no es atómico en `DatabaseCache` (get + set, `django/core/cache/backends/base.py:263-273`), así que no se usa. Cada intento reserva un lugar con `cache.add` sobre claves `<balde>:<número de ventana>:<n>` (número de ventana = `int(ahora // ventana)`, n de 0 al cupo − 1, con el timeout de la ventana): la clave nunca se reutiliza, así que en `DatabaseCache` siempre es un INSERT con clave única (un `add` sobre una fila vencida haría SELECT + UPDATE sin lock, `db.py:174-186`), y en LocMem toma un lock. Si ningún `add` entra, el balde está lleno. La reserva se hace en `post`, **antes** de autenticar (panel y admin en `LimiteIngresoMixin`, token en `apps/api/views.py`): una petición sin lugar en algún balde no evalúa la contraseña. Si el ingreso sale bien, se suelta el lugar reservado en los tres baldes (por IP, por usuario y por usuario-IP) y el balde usuario-IP se vacía entero, como hoy `limpiar_usuario_ip`: un ingreso correcto no ocupa lugar. Si falla, queda contado. Ventana fija en lugar de deslizante: se documenta en el docstring.
  - System check `accounts.E001` registrado en `AccountsConfig.ready` con `Tags.database` (así solo corre cuando el comando pasa `databases`, como `migrate` o `check --database`): con `DEBUG=False` falla si existe un `User` con `username__startswith="demo-"`; con `DEBUG=True` no consulta; si la tabla todavía no existe (`DatabaseError`, primer `migrate` sobre una base vacía), no falla.
  - Los tests de caché compartida crean dos alias `DatabaseCache` sobre la misma tabla (`override_settings(CACHES=…)` y `createcachetable`) y cuentan en uno y leen en el otro. `ReservaAtomicaTests` es un `TransactionTestCase` sobre `DatabaseCache`, con hilos que intentan a la vez (cada hilo con su conexión, que cierra al terminar), y afirma que se contaron exactamente `cupo` fallos (ni más ni menos: un `DatabaseError` silencioso de `add` no lo satisface). Una segunda ráfaga, después de vencer la primera ventana (tiempo simulado), también cuenta exactamente `cupo`. Además, con N hilos y contraseña errónea, un mock de `authenticate` afirma que la contraseña se evaluó exactamente `cupo` veces. `test_ingreso_correcto_suelta_el_lugar` hace más de `cupo` ingresos correctos desde la misma IP y afirma que los baldes por IP y por usuario siguen vacíos.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - `[grep-0]` `grep -n "hashlib" apps/accounts/limites.py`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`

### T2 — Middlewares de cabecera de caché y tope de cuerpo, y filtro de logging

- **Ola**: 1
- **Depende de**: —
- **Puede tocar**: `config/middleware.py`, `config/registro.py`, `config/tests/test_middleware_despliegue.py`, `config/tests/test_registro_despliegue.py`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/settings/`, `config/urls.py`, `config/tests/test_registro.py`, `apps/`
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 350 líneas agregadas
- **Qué hacer**:
  - `CacheControlApiMiddleware`: toda respuesta cuyo `request.path` empiece con `/api/v1/` sale con `no-store` (también 304 y 4xx). Si la cabecera ya contiene `no-store` (las 4 vistas con `private, no-store`), no se toca; el resto de las rutas no cambia.
  - `TopeCuerpoMiddleware`, pensado para ir antes de `CsrfViewMiddleware`: decide por `CONTENT_LENGTH` sin leer el cuerpo. 64 KB en `/panel/ingresar/` y `/admin/login/`; en los demás POST, `TAMANO_MAXIMO` de `apps/sitios/planos.py` más 1 MB. Más grande: 413. Un POST con `Transfer-Encoding` y sin `Content-Length` válido: 411.
  - El test del login con 5 MB usa `Client(enforce_csrf_checks=True)`, exige 413 exacto y afirma con un `mock.patch` que `MultiPartParser.parse` y `TemporaryFileUploadHandler.new_file` nunca se llamaron: un 403 de CSRF no lo satisface.
  - `FiltroDatosPersonales`: suma coordenadas (`lat`, `lng`, `latitude`, `longitude`), `cookie`, `session`, `teléfono` con tilde, `dni` y `cuil`. Deja de ocultar claves inocuas (`access_count`, `secretaria`) sin perder ninguna de las que oculta hoy: los dígitos separan segmentos (`new_password1`) y se conservan las subcadenas compuestas sensibles (`password`, `contrasena`, `csrfmiddlewaretoken`, `sessionid`). El test existente `FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas` no se modifica y sigue pasando.
  - Los tests registran los middlewares con `modify_settings(MIDDLEWARE=…)`; el cableado en `base.py` lo hace T6.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`

### T3 — "Atrasado" con una sola definición y filtro en Turnos

- **Ola**: 1
- **Depende de**: —
- **Puede tocar**: `apps/visitas/consultas_turnos.py`, `apps/visitas/panel_views.py`, `apps/visitas/templates/visitas/panel/_listado.html`, `apps/visitas/tests/test_filtro_atrasado.py`, `apps/sitios/panel_views.py`, `apps/visitas/tests/test_panel_rediseno.py` (solo `TurnosAgrupadosTests.test_atrasados_primero_en_hoy_con_chip` y `test_realizados_incluye_cancelados_y_pagina`: buscan la etiqueta de la fila, no el texto en toda la página)
- **No puede tocar**: `docs/planes/`, `docs/`, `config/`, `apps/visitas/models.py`, `apps/visitas/migrations/`, `apps/api/`, `apps/accounts/`, `apps/productos/`
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 7: Performance Optimization y § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 300 líneas agregadas
- **Qué hacer**:
  - `apps/visitas/consultas_turnos.py`: `condicion_atrasado(hoy)` devuelve `Q(estado=Visita.Estado.PENDIENTE, programada_para__lt=hoy)` y `es_atrasado(visita, hoy)` la versión en Python. Docstring en español.
  - `ListadoVisitas`: ofrece `("atrasado", "Atrasado")` junto a los estados; con `estado=atrasado` filtra con `condicion_atrasado` y se combina con los demás filtros. "Pendiente" sigue incluyendo los atrasados. `agrupar` usa `es_atrasado`.
  - `apps/sitios/panel_views.py` `_turnos_de_hoy` usa `condicion_atrasado` en el `Case`.
  - Tests: el filtro solo (solo pendientes con fecha anterior a hoy, todos con la etiqueta), abiertos y cerrados nunca aparecen, combinado con el filtro de empleado, aislamiento entre empresas y "Pendiente" con atrasados.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_filtro_solo_muestra_atrasados_con_etiqueta --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_abiertos_y_cerrados_nunca_aparecen --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_combinado_con_empleado --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_aislamiento_entre_empresas --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_pendiente_incluye_atrasados --keepdb`
  - `[grep-0]` `grep -n "programada_para__lt=hoy" apps/sitios/panel_views.py apps/visitas/panel_views.py`
  - `[grep-1]` `grep -n "def condicion_atrasado" apps/visitas/consultas_turnos.py`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas apps.sitios --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T3`

### T4 — Renglón "Dosis habitual" en el formulario de producto

- **Ola**: 1
- **Depende de**: —
- **Puede tocar**: `apps/productos/templates/productos/panel/formulario.html`, `apps/productos/panel_forms.py`, `apps/productos/tests/test_formulario_dosis.py`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/`, `apps/productos/models.py`, `apps/productos/migrations/`, `templates/panel/partials/formulario.html`
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 150 líneas agregadas
- **Qué hacer**: el template del producto dibuja los campos visibles como el parcial genérico, pero `dosis_habitual` y `unidad_dosis_habitual` van en un solo renglón con la etiqueta "Dosis habitual", la ayuda "Por ejemplo, 5 ml/l" y los errores de los dos campos en ese renglón. Ambos inputs conservan un `label` accesible. Sin cambio de modelo.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_un_solo_renglon_dosis_habitual --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_numero_sin_unidad_muestra_error_en_el_renglon --keepdb`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 150 --subtarea T4`

### T5 — Workflow de GitHub Actions con Postgres

- **Ola**: 1
- **Depende de**: —
- **Puede tocar**: `.github/workflows/ci.yml`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/`, `apps/`, `requirements.txt`
- **Skill a leer antes**: `.claude/skills/convenciones-proyecto/SKILL.md` § Comandos
- **Worktree**: sí
- **Presupuesto**: 80 líneas agregadas
- **Qué hacer**: en cada `pull_request` a `main`: servicio `postgres:16` con usuario, clave y base de prueba (valores de prueba, sin secretos); Python 3.13 desde `.python-version`; `pip install -r requirements.txt`; `ruff check .`; `manage.py check`, `manage.py makemigrations --check --dry-run` y `manage.py test` con `DJANGO_ENV=development` y `DATABASE_URL=postgres://…@localhost:5432/…`. Permisos mínimos (`contents: read`).
- **Criterios**:
  - `[existe]` `.github/workflows/ci.yml`
  - `[grep-1]` `grep -n "image: postgres:16" .github/workflows/ci.yml`
  - `[grep-0]` `grep -n "secrets\." .github/workflows/ci.yml`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 80 --subtarea T5`

### T6 — Integración ola 1 (principal)

- **Ola**: 1 (después de verificar T1 a T5)
- **Depende de**: T1, T2, T3, T4, T5
- **Puede tocar**: `config/settings/base.py`
- **Pasos**:
  1. Revisar `bash .claude/hooks/cambios.sh . <rama_base>` de cada subtarea, no los informes.
  2. Desde la raíz (en `plan/despliegue-railway`), `bash .claude/hooks/worktree-integrar.sh despliegue-railway T<n> plan/despliegue-railway <ruta>...` por cada subtarea, de a una, con `verificar.py tarea` tras cada integración.
  3. Commit `T6:` en `config/settings/base.py`: `TopeCuerpoMiddleware` justo después de `SecurityMiddleware`, `CacheControlApiMiddleware` primero de la lista (último en procesar la respuesta) y el comentario de `DATA_UPLOAD_MAX_NUMBER_FILES` corregido a `MAX_FOTOS` (2) más margen.
  4. `git push -u origin plan/despliegue-railway` y `gh pr create --draft --base main` para que CI corra contra Postgres.
- **Presupuesto**: `bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`
- **Criterios**:
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T1: integra despliegue-railway-T1"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T2: integra despliegue-railway-T2"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T3: integra despliegue-railway-T3"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T4: integra despliegue-railway-T4"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T5: integra despliegue-railway-T5"`
  - `[grep-1]` `grep -n "config.middleware.TopeCuerpoMiddleware" config/settings/base.py`
  - `[grep-1]` `grep -n "config.middleware.CacheControlApiMiddleware" config/settings/base.py`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`

### T7 — Validadores del entorno de producción

- **Ola**: 2
- **Depende de**: T6
- **Puede tocar**: `config/entorno.py`, `config/tests/test_entorno.py`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/settings/`, `config/tests/test_settings.py`, `config/tests/test_empresa.py`, `config/middleware.py`, `config/registro.py`, `apps/`, `railway.json`, `.env.example`
- **Skill a leer antes**: `.claude/skills/convenciones-proyecto/SKILL.md` § Variables de entorno
- **Worktree**: sí
- **Presupuesto**: 300 líneas agregadas
- **Qué hacer**:
  - `config/entorno.py`, sin importar settings: un validador puro por variable que recibe el valor crudo (o `None`) y devuelve el valor normalizado o lanza `ImproperlyConfigured` con un mensaje en español que nombra la variable y da un ejemplo válido; y la constante `VARIABLES_OBLIGATORIAS_PROD` (`SECRET_KEY`, `DATABASE_URL`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `SITE_URL`, `NUM_PROXIES`, `CORREO_PLATAFORMA`, `MEDIA_ROOT`).
  - Reglas: `validar_num_proxies` solo dígitos ASCII, entre 1 y 5; `validar_site_url` origen `https` sin ruta, consulta ni fragmento, y no `localhost` ni loopback; `validar_csrf_trusted_origins` lista no vacía, solo `https`, sin `*`; `validar_allowed_hosts` lista no vacía, sin `*`; `validar_no_vacia` para `CORREO_PLATAFORMA` y `MEDIA_ROOT`; `variables_railway(entorno)` devuelve las claves que empiezan con `RAILWAY_`.
  - Tests unitarios, uno por regla, sin subprocesos.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_num_proxies_rechaza_faltante_no_ascii_y_fuera_de_rango --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_exige_origen_https_sin_ruta_ni_localhost --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_csrf_trusted_origins_solo_https_sin_comodines --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_allowed_hosts_sin_comodin --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_no_vacia_rechaza_vacio_y_espacios --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_railway_detecta_cualquier_prefijo --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T7`

### T8 — Tests que fallan solo en Postgres

- **Ola**: 2
- **Depende de**: T6
- **Puede tocar**: `apps/panel/tests/test_cargar_demo.py`, `apps/visitas/tests/test_comandos.py`, `apps/visitas/tests/test_api.py` (los que fallan solo en Postgres en el run de CI de T6, 51661143210). Código que no es de test: solo con contrato modificado.
- **No puede tocar**: `docs/planes/`, `docs/`, `config/`, `apps/api/`, `.github/`, `requirements.txt`, migraciones
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 300 líneas agregadas
- **Qué hacer**: corregir cada test que falla solo en Postgres (orden sin `order_by`, ids fijos, secuencias, conteos de consultas) sin cambiar lo que prueba. Una falla propia de Linux y no de Postgres (por ejemplo, librerías del sistema) se corrige en `.github/workflows/ci.yml` en T9, no acá. Si el run de T6 ya está en verde, T8 no hace cambios y se anota. Que la suite quede en verde contra Postgres lo comprueba T9 con `gh pr checks`.
- **Criterios**:
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T8`

### T9 — Integración ola 2 y CI en verde (principal)

- **Ola**: 2 (después de verificar T7, T8 y T13)
- **Depende de**: T7, T8, T13
- **Puede tocar**: `.github/workflows/ci.yml`
- **Pasos**:
  1. Revisar `bash .claude/hooks/cambios.sh . <rama_base>` de cada subtarea, no los informes.
  2. Desde la raíz, `worktree-integrar.sh` de T7, después de T8 y después de T13, con `verificar.py tarea` tras cada una.
  3. Si quedan fallas de CI propias de Linux (no de Postgres), commit `T9:` en `.github/workflows/ci.yml`.
  4. `git push` de `plan/despliegue-railway` y CI en verde.
- **Presupuesto**: `bash .claude/hooks/presupuesto.sh . '<commit_base>' 40 --subtarea T9`
- **Criterios**:
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T7: integra despliegue-railway-T7"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T8: integra despliegue-railway-T8"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T13: integra despliegue-railway-T13"`
  - `[cmd]` `gh pr checks plan/despliegue-railway`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 40 --subtarea T9`

### T10 — Settings de producción con los validadores (principal)

- **Ola**: 2 (después de T9)
- **Depende de**: T9
- **Puede tocar**: `config/settings/base.py`, `config/settings/dev.py`, `config/settings/prod.py`, `config/tests/test_entorno_prod.py`, `config/tests/test_settings.py`, `config/tests/test_empresa.py`, `config/tests/test_ajustes_ingreso.py` (solo `test_drf_usa_el_mismo_num_proxies`: exige la clave que esta subtarea saca de `REST_FRAMEWORK`)
- **No puede tocar**: `docs/planes/`, `docs/`, `apps/`, `config/entorno.py`, `config/middleware.py`, `config/registro.py`
- **Worktree**: no (el principal en `plan/despliegue-railway`; dueño de `config/settings/`)
- **Presupuesto**: 350 líneas agregadas
- **Qué hacer**: Commits `T10:` del principal (dueño de `config/settings/`): `prod.py` llama a los validadores de `config/entorno.py` y define `CACHES` con `django.core.cache.backends.db.DatabaseCache` en la tabla `cache_detach`; `NUM_PROXIES` se lee en un solo lugar (`base.py`; sale de `REST_FRAMEWORK`); `dev.py` aborta con `variables_railway`; los tests de subproceso en `config/tests/test_entorno_prod.py` (uno por variable faltante o inválida, el arranque válido, la caché en base y `DJANGO_ENV=development` con solo `RAILWAY_PROJECT_ID`; el de `migrate` usa una `DATABASE_URL` SQLite en un directorio temporal por corrida, nunca la `prod-test.sqlite3` fija) y los tests de producción existentes de `config/tests/test_settings.py` y `config/tests/test_empresa.py` con el conjunto válido completo. Al terminar, `git push` y CI en verde.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_arranca_con_conjunto_valido --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_num_proxies --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_num_proxies_invalido --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_site_url --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_site_url_invalida --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_csrf_trusted_origins --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_csrf_trusted_origins_invalido --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_allowed_hosts_comodin --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_correo_plataforma --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_media_root --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_produccion_usa_cache_en_base_de_datos --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_migrate_de_produccion_sobre_base_vacia_no_falla_el_check --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.DesarrolloEnRailwayTests.test_aborta_con_solo_railway_project_id --keepdb`
  - `[grep-0]` `grep -n "\"NUM_PROXIES\": NUM_PROXIES" config/settings/base.py`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - `[cmd]` `gh pr checks plan/despliegue-railway`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T10`

### T11 — Guía de despliegue, `.env.example` y configuración de Railway

- **Ola**: 3
- **Depende de**: T10
- **Puede tocar**: `docs/despliegue.md`, `.env.example`, `.railway/railway.ts`, `.railway/package.json`, `.railway/package-lock.json`, `railway.json` (se borra), `config/tests/test_documentacion_despliegue.py`
- **No puede tocar**: `docs/planes/`, `config/settings/`, `config/entorno.py`, `apps/`, `.github/`
- **Skill a leer antes**: `.claude/skills/convenciones-proyecto/SKILL.md` § Variables de entorno
- **Worktree**: sí
- **Presupuesto**: 500 líneas agregadas
- **Qué hacer**:
  - Railway dio de baja `railway.json` (los servicios nuevos no lo admiten; deja de leerse el 2027-01-01): se borra y lo reemplaza `.railway/railway.ts`, que el usuario aplica con `railway config apply` sobre un proyecto nuevo. `.railway/package.json` fija la versión exacta del paquete `railway`, con su lock.
  - Servicio web: build `python manage.py collectstatic --noinput`; `preDeployCommand` con `python manage.py migrate --noinput && python manage.py createcachetable`; `startCommand` `gunicorn config.wsgi --bind 0.0.0.0:$PORT --workers 2 --timeout 120` (supera los 15 s del PDF más la subida de un plano de 20 MB con un enlace lento); reinicio `ON_FAILURE`; volumen en `/data`; Postgres.
  - Servicio cron: `cronSchedule` `0 * * * *`, `startCommand` `python manage.py cerrar_visitas_abiertas` y `restartPolicyType` `NEVER`; sin `preDeployCommand` (las migraciones las corre solo el servicio web) y sin volumen (el comando no lee `media/`). Toma del web las variables por referencia, salvo `SECRET_KEY`, que es propia. Sin secretos ni datos de contacto en el archivo.
  - `.env.example`: todas las variables que lee un setting, con un ejemplo y su efecto; sin `STORAGE_BACKEND` ni las de AWS.
  - `docs/despliegue.md` reescrito como pasos numerados para el usuario: proyecto, Postgres, volumen en `/data`; cada variable con un ejemplo (también `ATRASO_MAXIMO_APP_HORAS` y `VISITA_ABIERTA_TOPE_HORAS`, con efecto y valor por defecto); `showmigrations` previo (P-flujo-sitio-15); `migrate` y `createcachetable`; usuario `plataforma`, primera empresa y su administrador; aplicar `.railway/railway.ts` (revisando `railway config plan` antes) y comprobar el servicio cron, una ejecución por hora; comprobar `NUM_PROXIES` en la instancia real, porque Railway no garantiza la cantidad de saltos; comprobaciones posteriores (login, alta de sitio, subida de plano, QR, `/admin/` solo plataforma, ingreso desde la app); dominio definitivo y cambio de `SITE_URL`; respaldo de Postgres y del volumen; volver atrás un despliegue, con la advertencia de `sitios.0005` (P-puntos-control-6).
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_nombra_las_variables_obligatorias_y_de_horas --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_cron_una_ejecucion_por_hora --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_env_example_sin_variables_que_nadie_lee --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_solo_el_web_migra_y_monta_el_volumen --keepdb`
  - `[no-existe]` `railway.json`
  - `[existe]` `.railway/package-lock.json`
  - `[grep-1]` `grep -n "\-\-workers 2 \-\-timeout 120" .railway/railway.ts`
  - `[grep-1]` `grep -n "cronSchedule" .railway/railway.ts`
  - `[grep-1]` `grep -n "createcachetable" .railway/railway.ts`
  - `[grep-0]` `grep -n "STORAGE_BACKEND" .env.example`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 500 --subtarea T11`

### T12 — Integración ola 3 y cierre (principal)

- **Ola**: 3 (después de verificar T11 y T14)
- **Depende de**: T11, T14
- **Pasos**:
  1. Revisar `bash .claude/hooks/cambios.sh . <rama_base>` de T11 y de T14 e integrarlas desde la raíz.
  2. En `## Pendientes que deja este plan`: `cierra:` de los 11 importantes y de los menores resueltos; `etiqueta: … → despues` con motivo para los demás; las decisiones `(usuario)` de este plan.
  3. Push, CI en verde y el PR pasa a listo (`gh pr ready`).
  4. `verificar.py todo`, `revisor` en modo cierre, `auditor-seguridad`, `medir_metodo.py --registrar` y `cierre: despliegue-railway`.
- **Presupuesto**: no aplica (solo merges y commits `registro:`)
- **Criterios**:
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T11: integra despliegue-railway-T11"`
  - `[cmd]` `git log --oneline plan/despliegue-railway | grep -q "T14: integra despliegue-railway-T14"`
  - `[cmd]` `gh pr checks plan/despliegue-railway`
  - `[cmd]` `py -3 .claude/hooks/pendientes.py --etiqueta despliegue --json | py -3 -c "import json,sys; d=json.load(sys.stdin); n=sum(1 for p in d['abiertos'] if p['severidad'] in ('bloqueante','importante')); print(n); sys.exit(1 if n else 0)"`

### T13 — Casos límite de los validadores del entorno

- **Ola**: 2 (después de integrar T7)
- **Depende de**: T7
- **Puede tocar**: `config/entorno.py`, `config/tests/test_entorno.py`
- **No puede tocar**: `docs/planes/`, `docs/`, `config/settings/`, `config/tests/test_settings.py`, `config/tests/test_empresa.py`, `config/middleware.py`, `config/registro.py`, `apps/`, `railway.json`, `.env.example`
- **Skill a leer antes**: `.claude/skills/convenciones-proyecto/SKILL.md` § Variables de entorno
- **Worktree**: sí
- **Presupuesto**: 100 líneas agregadas
- **Qué hacer**: lo que no entró en el presupuesto de T7. `validar_site_url` rechaza también `0.0.0.0`, las formas abreviadas de IPv4 (`127.1`, `2130706433`, `0x7f000001`) y la IPv4 local mapeada en IPv6; un test fija la lista de `VARIABLES_OBLIGATORIAS_PROD`.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_rechaza_formas_abreviadas_de_ip_local --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_obligatorias_de_produccion --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 100 --subtarea T13`

### T14 — Correcciones del cierre

- **Ola**: 3 (después de integrar T11)
- **Depende de**: T11
- **Puede tocar**: `apps/accounts/limites.py`, `apps/accounts/tests/test_limites_despliegue.py`, `apps/productos/templates/productos/panel/formulario.html`, `static/css/panel.css`, `apps/productos/tests/test_formulario_dosis.py`, `config/registro.py`, `config/tests/test_registro_despliegue.py`, `config/tests/test_middleware_despliegue.py`, `docs/despliegue.md`, `config/tests/test_documentacion_despliegue.py`
- **No puede tocar**: `docs/planes/`, `config/settings/`, `config/middleware.py`, `config/entorno.py`, `apps/api/`, `apps/visitas/`, `apps/sitios/`, `.github/`, `.railway/`, migraciones
- **Skill a leer antes**: `.agents/skills/django-conventions/SKILL.md` § Task 8: Testing Django Applications
- **Worktree**: sí
- **Presupuesto**: 250 líneas agregadas
- **Qué hacer**: la única ronda de correcciones de la revisión y la auditoría de cierre.
  - Renglón "Dosis habitual": la CSP bloquea el atributo `style`; la regla `.renglon-dosis` pasa a `static/css/panel.css` y ningún template lleva `style=`.
  - `test_pagina_del_panel_no_cambia_cabeceras` comparaba la misma configuración: prueba una respuesta sin `Cache-Control` fuera de `/api/v1/` y falla si se quita el filtro de ruta.
  - Balde lleno: se leen los lugares con una sola consulta (`cache.get_many`) antes de intentar `cache.add`; la reserva sigue siendo atómica porque decide `add`.
  - Guía, paso de `NUM_PROXIES`: comprobación directa de la IP que cuenta la aplicación, con aviso de que la ventana de 15 minutos es fija; las dos pruebas actuales quedan como confirmación.
  - `FiltroDatosPersonales`: vuelve a ocultar las claves que ocultaba antes de T2 (`access_key`, `clientSecret`, `apiToken`, `clienteCuit`, `access_jwt`) sin volver a ocultar `access_count` ni `secretaria`.
- **Criterios**:
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.BaldeLlenoTests.test_balde_lleno_no_intenta_reservar --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_renglon_se_arma_con_la_hoja_de_estilos --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_claves_compuestas_que_ya_ocultaba --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_fuera_de_la_api_no_agrega_cache_control --keepdb`
  - `[test]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_comprueba_num_proxies_con_la_clave_real --keepdb`
  - `[cmd]` `PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api apps.productos config --keepdb`
  - `[cmd]` `bash .claude/hooks/presupuesto.sh . '<commit_base>' 250 --subtarea T14`

## Registro de verificación

commit_base: 868d148

| Tarea | Estado | Commit | Recibo |
|---|---|---|---|
| T1 | PASA | a2d8548 | 84f2066 |
| T2 | PASA | 0bf78ef | 84f2066 |
| T3 | PASA | 20bde00 | 84f2066 |
| T4 | PASA | a351baa | 84f2066 |
| T5 | PASA | 2a39049 | 84f2066 |
| T6 | PASA | d4a1cee | 84f2066 |
| T7 | PASA | fc08dcd | 0523c63 |
| T8 | PASA | c6f6891 | 7e9ea90 |
| T9 | PASA | — | 5a1df39 |
| T10 | PASA | 19bef74 | 19bef74 |
| T11 | PASA | ceac329 | f75986b |
| T12 | PASA | — | 015d253 |
| T13 | PASA | 144374b | 9c97599 |
| T14 | PASA | b8122e5 | 6103ca5 |

### Revisiones

| Fecha | Modo | Bloqueantes | Decisiones | Menores |
|---|---|---|---|---|
| 2026-12-14 19:20 | plan | 6 | 0 | 4 |
| 2026-12-14 19:23 | plan | 1 | 0 | 4 |
| 2026-12-14 19:23 | plan | 1 | 0 | 1 |
| 2026-12-14 19:24 | plan | 0 | 0 | 3 |
| 2026-12-25 16:19 | cierre (T1 a T10 y T13) | 2 | 0 | 6 |
| 2026-12-25 16:19 | cierre (T11) | 0 | 1 | 6 |
| 2026-12-25 16:27 | cierre (T14) | 0 | 0 | 0 |

Auditoría: 2026-12-25 16:19 — 0 bloqueantes, 2 importantes, 3 menores, 5 observaciones
Hallazgos: 2 bloqueantes de la revisión, 2 importantes y 1 observación (filtro de logging) de la auditoría a T14, confirmados como resueltos por el revisor y el auditor; el resto en `### Problemas`

### Decisiones del plan

- 2026-12-14 — T5: el workflow instala `libpango-1.0-0` y `libpangoft2-1.0-0` con apt — WeasyPrint las necesita en ubuntu-latest; es una falla propia de Linux y cae en el archivo de T5 — (agente) — reemplaza a: (nada)
- 2026-12-14 — T4: el renglón "Dosis habitual" muestra "Por ejemplo, 5 ml/l" y además el `help_text` existente de `dosis_habitual` — el contrato no prohíbe conservar la explicación de dosis y cantidad, y `test_dosis_habitual.py:82` la exige — (agente) — reemplaza a: (nada)
- 2026-12-14 — T1: los tests de ráfaga usan un backend `DatabaseCache` con reintento ante "table is locked" y `PRAGMA read_uncommitted` en los hilos, solo con SQLite — SQLite en memoria compartida bloquea al instante en lugar de esperar; la atomicidad probada sigue siendo la del INSERT con clave única, y en CI corre sobre Postgres — (agente) — reemplaza a: (nada)
- 2026-12-14 — T2: en `/api/v1/` el 413 y el 411 de `TopeCuerpoMiddleware` salen como `Response` de DRF con `{"detalle", "campos"}` — `docs/contrato-api.md` y el test existente de `CrearRevisionTests` exigen ese formato — (agente) — reemplaza a: (nada)
- 2026-12-14 — el ajuste de `config/tests/test_settings.py` por el orden de middlewares se adelanta como commit `T10:` justo después de T6 — sin él CI no puede quedar en verde en T9 y T8 no puede tocar `config/` — (agente) — reemplaza a: (nada)
- 2026-12-14 — en T10 `CACHES` de producción fija `MAX_ENTRIES` alto para `DatabaseCache` — con el valor por defecto (300) cada intento fallido reserva hasta decenas de claves y el cull podría desalojar reservas de los baldes — (agente) — reemplaza a: (nada)
- 2026-12-24 — T8: archivos que fallan solo en Postgres en el run 51661143210 (14 fallas de 1249 tests): `apps/panel/tests/test_cargar_demo.py`, `apps/visitas/tests/test_comandos.py` y `apps/visitas/tests/test_api.py` — la lista exacta que pide el contrato antes de delegar — (agente) — reemplaza a: (nada)
- 2026-12-24 — T8: los tests de los comandos demo sustituyen `apps.panel.demo._es_sqlite` en lugar de saltearse en Postgres — la guarda ya tiene su test propio y así CI sigue corriendo esos tests — (agente) — reemplaza a: (nada)

## Pendientes que deja este plan

### Problemas

- P-despliegue-railway-1 [menor] `ThrottleToken` y `ThrottleRenovacion` guardan la IP en claro en la clave (`apps/api/views.py`, `get_ident`), y con `DatabaseCache` queda en la base y en sus respaldos. Devolver el HMAC de `grupo_de_ip` (auditoría de cierre, 3).
- P-despliegue-railway-2 [menor] Un administrador puede crear un usuario `demo-*` y el siguiente `migrate` aborta con `accounts.E001`, sin desplegar para ninguna empresa. Rechazar el prefijo en `UsuarioEdicionForm.clean_username` y en `crear_usuario` (auditoría de cierre, 4).
- P-despliegue-railway-3 [menor] `test_pedido_demasiado_grande_da_413_sin_escribir_a_disco` (`apps/visitas/tests/test_api.py`) ya no llega a la vista: `TopeCuerpoMiddleware` corta antes y la guarda de 17 MB queda sin test. Usar `MAX_BYTES_PEDIDO + 1` (revisión de cierre).
- P-despliegue-railway-4 [menor] `docs/contrato-api.md` no dice que cualquier POST de `/api/v1/` puede dar 413 y 411. Agregar una línea en Errores y avisar a `detach-app` (revisión de cierre).
- P-despliegue-railway-5 [menor] `test_filtro_solo_muestra_atrasados_con_etiqueta` busca "Atrasado" en toda la página, donde ya está la opción del filtro, y `_ocupados` de `test_limites_despliegue.py` cuenta siempre la ventana de `INICIO` (revisión de cierre).
- P-despliegue-railway-6 [menor] `NUM_PROXIES` se lee en `base.py` con reglas laxas y se revalida en `prod.py`: el comentario "Única fuente" es inexacto y un valor no numérico da el mensaje de `base.py`, sin ejemplo (revisión de cierre).
- P-despliegue-railway-7 [menor] Textos desactualizados: `README.md` y `convenciones-proyecto` § Variables de entorno (obligatorias de producción, `STORAGE_BACKEND`, `AWS_*`) y "cron diario" en la ayuda de `cerrar_visitas_abiertas` (revisión de cierre).
- P-despliegue-railway-8 [menor] La guía y `.env.example` llaman máximo a `ATRASO_MAXIMO_HORAS`, pero una carga manual más atrasada se acepta marcando `confirmar_atraso` (`apps/visitas/services.py`) (revisión de cierre).
- P-despliegue-railway-9 [menor] `test_solo_el_web_migra_y_monta_el_volumen` no comprueba que el pre-deploy corra `migrate`, y el test del cron acepta cualquier comando y no mira `restartPolicyType` (revisión de cierre).
- P-despliegue-railway-10 [menor] Un JSON de más de 2,5 MB a `/api/v1/auth/token/` da 500: `RequestDataTooBig` llega sin traducir a `manejar_excepcion` (preexistente). Traducirlo a 413 (auditoría de cierre, 9).
- P-despliegue-railway-11 [observación] `validar_allowed_hosts` acepta `.dominio`, que para Django es un comodín de subdominios (auditoría de cierre, 6).
- P-despliegue-railway-12 [observación] `SECRET_KEY` solo se exige no vacía en producción; exigir 50 caracteres (auditoría de cierre, 7).
- P-despliegue-railway-13 [observación] El paso 1.3 de `docs/despliegue.md` escribe la URL de la base en la línea de comandos y queda en el historial; cargarla con `read -s` (auditoría de cierre, 10).
- P-despliegue-railway-14 [observación] `guardia_bash.py` y la lista `deny` no frenan `railway config apply`, que cambia producción; `railway config plan` puede seguir permitido. Los permisos los cambia el usuario (revisión de cierre).
- P-despliegue-railway-15 [observación] `.railway/railway.ts` compila y arma el grafo, pero nadie lo aplicó: que Railway resuelva `preserve()`, `isSealed`, las referencias y el volumen se comprueba en el primer `railway config plan` del usuario.
- P-despliegue-railway-16 [observación] `revisar_plan.py` acepta en `Puede tocar` un comodín en medio de la ruta (`apps/*/tests/`) que `verificar.py` no reconoce; `guardia_bash.py` lee `2>&1` tras `git push` como un remoto.

### Decisiones

- 2026-12-14 — `cerrar_visitas_abiertas` corre como servicio cron de Railway una vez por hora — con uno diario el tope real llega a 60 h (P-trabajo-sin-conexion-17) — (usuario) — reemplaza a: (nada)
- 2026-12-14 — la reserva atómica de los baldes de ingreso (P-limites-ingreso-5) entra en el plan de despliegue — con caché compartida una ráfaga concurrente pasaría el cupo — (usuario) — reemplaza a: (nada)
- 2026-12-14 — gunicorn corre con 2 workers en Railway — el hijo del rasterizado de PDF puede usar 2 GiB; más workers suben memoria y costo — (usuario) — reemplaza a: (nada)
- 2026-12-14 — los baldes de ingreso pasan de ventana deslizante a ventana fija — la reserva atómica con `cache.add` lo exige; en el borde de ventana se admite hasta el doble del cupo — (usuario) — reemplaza a: (nada)

### Etiquetas

- etiqueta: P-api-movil-21 → despues — el tope de cuerpo ya acota lo escrito a disco (21 MB) y el de archivos es 12; quedan las rutas relativas de las fotos del historial
- etiqueta: P-api-movil-4 → despues — solo importa si entran endpoints de administrador a `/api/v1/`
- etiqueta: P-pendientes-heredados-7 → despues — HEIC, retención y supresión: decisiones aparte del despliegue
- etiqueta: P-pendientes-heredados-11 → despues — decisión de retención; la base de producción nace vacía
- etiqueta: P-pendientes-heredados-26 → despues — T2 y T14 cubren las claves; quedan los mensajes ya formateados
- etiqueta: P-puntos-control-16 → despues — la base de producción nace vacía: no hay visitas previas
- etiqueta: P-puntos-control-29 → despues — endurecer el hijo del rasterizado no bloquea el despliegue
- etiqueta: P-puntos-control-30 → despues — el timeout de 120 s lo cumple; falta comprobar `RLIMIT_AS` en Linux
- etiqueta: P-robustez-datos-7 → despues — la suite corre en Postgres en CI; faltan pruebas de bloqueos con concurrencia real
- etiqueta: P-robustez-listados-7 → despues — prueba en navegador que hace el usuario
- etiqueta: P-robustez-listados-12 → despues — defensa en profundidad
- etiqueta: P-demo-cliente-3 → despues — datos de demo en una instancia alojada: decisión nueva del usuario
- etiqueta: P-multiempresa-7 → despues — el check de `demo-*` ya está (T1); queda seguir los cambios de simplejwt

### Cierra

- cierra: P-limites-ingreso-1 — T1: `get_ident` usa `grupo_de_ip`, con IPv6 por /64
- cierra: P-limites-ingreso-2 — T1: `grupo_de_ip` desmapea `::ffff:a.b.c.d`
- cierra: P-limites-ingreso-3 — T7 y T10: `NUM_PROXIES` es obligatoria en producción, de 1 a 5
- cierra: P-limites-ingreso-5 — T1: reserva atómica con `cache.add`, antes de evaluar la contraseña
- cierra: P-limites-ingreso-6 — T1: claves de los baldes con `salted_hmac` (los throttles de DRF, en P-despliegue-railway-1)
- cierra: P-limites-ingreso-8 — T7: solo dígitos ASCII entre 1 y 5
- cierra: P-limites-ingreso-9 — T10: `NUM_PROXIES` sale de `REST_FRAMEWORK`
- cierra: P-pendientes-heredados-15 — T10: `dev.py` aborta con cualquier variable `RAILWAY_*`
- cierra: P-pendientes-heredados-21 — T10: `NUM_PROXIES` obligatoria y `DatabaseCache` compartida
- cierra: P-contrato-app-2 — T2 y T6: `TopeCuerpoMiddleware` corta por `Content-Length` antes de leer el cuerpo
- cierra: P-contrato-app-6 — T2 y T6: 64 KB en los dos logins, antes de `CsrfViewMiddleware`
- cierra: P-demo-cliente-1 — T10 y T11: `MEDIA_ROOT` obligatoria y volumen en `/data`
- cierra: P-demo-cliente-4 — T7 y T10: `variables_railway` mira el prefijo `RAILWAY_`
- cierra: P-demo-cliente-5 — T11 y T14: `NUM_PROXIES` en la infraestructura y en la guía, con su comprobación
- cierra: P-demo-cliente-6 — T7 y T10: solo orígenes https sin comodines
- cierra: P-demo-cliente-7 — T7 y T10: `*` no se acepta en `ALLOWED_HOSTS`
- cierra: P-demo-cliente-9 — T11: `.env.example` solo lleva variables que leen los settings, con test
- cierra: P-demo-cliente-13 — T11: `railway.json` se reemplaza por `.railway/railway.ts`, comprobado con los tipos del paquete oficial
- cierra: P-trabajo-sin-conexion-17 — T11: cron de Railway cada hora
- cierra: P-trabajo-sin-conexion-22 — T11: `VISITA_ABIERTA_TOPE_HORAS` está en la guía, con test
- cierra: P-panel-8 — T7 y T10: `SITE_URL` exige un origen https
- cierra: P-panel-16 — T10: el turno de Nominatim usa la caché compartida
- cierra: P-panel-23 — T2 y T6: todo POST tiene tope de cuerpo
- cierra: P-separacion-web-2 — T7, T10 y T13: `SITE_URL` https, sin ruta ni direcciones locales
- cierra: P-puntos-control-6 — la migración `sitios.0005` ya no existe (migraciones rehechas el 2026-10-20); la guía pide backup antes de migrar
- cierra: P-puntos-control-10 — T11: `cerrar_visitas_abiertas` programado cada hora
- cierra: P-sitio-publico-16 — WhiteNoise con `CompressedManifestStaticFilesStorage`: nombres con hash y caché larga
- cierra: P-flujo-sitio-15 — T11: la guía pide `showmigrations` sobre cualquier base preexistente; hoy no hay proyecto en Railway
- cierra: P-multiempresa-54 — T10: `CORREO_PLATAFORMA` obligatoria en producción
