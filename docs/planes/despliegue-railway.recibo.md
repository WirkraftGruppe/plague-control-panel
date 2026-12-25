## 2026-12-14 19:40 — tarea T5 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 2a39049
- Contrato: intacto (congelado en 868d148)
- Criterios:
  - PASA (exit 0, nuevo: —) `T5 [existe] .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [grep-1] grep -n "image: postgres:16" .github/workflows/ci.yml`
  - PASA (exit 1, nuevo: —) `T5 [grep-0] grep -n "secrets\." .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 80 --subtarea T5`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 1.2 s
- Veredicto: PASA

## 2026-12-14 19:42 — tarea T4 de 2026-12-14-despliegue-railway.md

- HEAD verificado: a351baa
- Contrato: intacto (congelado en 868d148)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_un_solo_renglon_dosis_habitual --keepdb`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_numero_sin_unidad_muestra_error_en_el_renglon --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 150 --subtarea T4`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 11.1 s
- Veredicto: PASA

## 2026-12-14 19:43 — tarea T2 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 6ea77e9
- Contrato: intacto (congelado en 868d148)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 42.0 s
- Veredicto: PASA

## 2026-12-14 19:49 — tarea T1 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 3cc2b92
- Contrato: intacto (congelado en 868d148)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - PASA (exit 1, nuevo: —) `T1 [grep-0] grep -n "hashlib" apps/accounts/limites.py`
  - PASA (exit 0, nuevo: —) `T1 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - PASA (exit 0, nuevo: —) `T1 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 44.8 s
- Veredicto: PASA

## 2026-12-14 20:04 — tarea T2 de 2026-12-14-despliegue-railway.md

- HEAD verificado: bc1b38f
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 57.5 s
- Veredicto: PASA

## 2026-12-14 20:08 — tarea T3 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 40e0b54
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_filtro_solo_muestra_atrasados_con_etiqueta --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_abiertos_y_cerrados_nunca_aparecen --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_combinado_con_empleado --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_aislamiento_entre_empresas --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_pendiente_incluye_atrasados --keepdb`
  - PASA (exit 1, nuevo: —) `T3 [grep-0] grep -n "programada_para__lt=hoy" apps/sitios/panel_views.py apps/visitas/panel_views.py`
  - PASA (exit 0, nuevo: —) `T3 [grep-1] grep -n "def condicion_atrasado" apps/visitas/consultas_turnos.py`
  - PASA (exit 0, nuevo: —) `T3 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas apps.sitios --keepdb`
  - PASA (exit 0, nuevo: —) `T3 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T3`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 58.3 s
- Veredicto: PASA

## 2026-12-14 20:11 — tarea T4 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 65535db
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_un_solo_renglon_dosis_habitual --keepdb`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_numero_sin_unidad_muestra_error_en_el_renglon --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 150 --subtarea T4`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 11.4 s
- Veredicto: PASA

## 2026-12-14 20:11 — tarea T5 de 2026-12-14-despliegue-railway.md

- HEAD verificado: a3dce6d
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T5 [existe] .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [grep-1] grep -n "image: postgres:16" .github/workflows/ci.yml`
  - PASA (exit 1, nuevo: —) `T5 [grep-0] grep -n "secrets\." .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 80 --subtarea T5`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 1.1 s
- Veredicto: PASA

## 2026-12-14 20:15 — tarea T1 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 1b3f9ed
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - FALLA (exit 1, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
    ```
    SystemCheckError: System check identified some issues:
    
    ERRORS:
    ?: (accounts.E001) Existen usuarios de demostración (`demo-*`) con DEBUG=False.
    	HINT: Bórrelos antes de desplegar: tienen una clave conocida.
    
    System check identified 1 issue (0 silenced).
    Found 1 test(s).
    ```
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - PASA (exit 1, nuevo: —) `T1 [grep-0] grep -n "hashlib" apps/accounts/limites.py`
  - PASA (exit 0, nuevo: —) `T1 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - PASA (exit 0, nuevo: —) `T1 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 61.7 s
- Veredicto: FALLA

## 2026-12-14 20:24 — tarea T1 de 2026-12-14-despliegue-railway.md

- HEAD verificado: edd0acb
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - PASA (exit 1, nuevo: —) `T1 [grep-0] grep -n "hashlib" apps/accounts/limites.py`
  - PASA (exit 0, nuevo: —) `T1 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - PASA (exit 0, nuevo: —) `T1 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 62.1 s
- Veredicto: PASA

## 2026-12-14 20:29 — tarea T2 de 2026-12-14-despliegue-railway.md

- HEAD verificado: ee00268
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 49.7 s
- Veredicto: PASA

## 2026-12-14 20:30 — tarea T6 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 9f2c33b
- Contrato: modificado y aceptado (c3f798c, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T1: integra despliegue-railway-T1"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T2: integra despliegue-railway-T2"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T3: integra despliegue-railway-T3"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T4: integra despliegue-railway-T4"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T5: integra despliegue-railway-T5"`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.TopeCuerpoMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.CacheControlApiMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - FALLA (exit 1, nuevo: —) `commits de la tarea dentro de Puede tocar`
    ```
    T6: cablea TopeCuerpoMiddleware y CacheControlApiMiddleware; corrige el comentario de MAX_FOTOS -> config/settings/base.py
    ```
- duración: 1.7 s
- Veredicto: FALLA

## 2026-12-14 20:34 — tarea T6 de 2026-12-14-despliegue-railway.md

- HEAD verificado: eef04b4
- Contrato: modificado y aceptado (a9d8307, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T1: integra despliegue-railway-T1"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T2: integra despliegue-railway-T2"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T3: integra despliegue-railway-T3"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T4: integra despliegue-railway-T4"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T5: integra despliegue-railway-T5"`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.TopeCuerpoMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.CacheControlApiMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 1.5 s
- Veredicto: PASA

## 2026-12-24 17:24 — tarea T1,T2,T3,T4,T5,T6 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 84f2066
- Contrato: modificado y aceptado (a9d8307, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - PASA (exit 1, nuevo: —) `T1 [grep-0] grep -n "hashlib" apps/accounts/limites.py`
  - PASA (exit 0, nuevo: —) `T1 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - PASA (exit 0, nuevo: —) `T1 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_filtro_solo_muestra_atrasados_con_etiqueta --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_abiertos_y_cerrados_nunca_aparecen --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_combinado_con_empleado --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_aislamiento_entre_empresas --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_pendiente_incluye_atrasados --keepdb`
  - PASA (exit 1, nuevo: —) `T3 [grep-0] grep -n "programada_para__lt=hoy" apps/sitios/panel_views.py apps/visitas/panel_views.py`
  - PASA (exit 0, nuevo: —) `T3 [grep-1] grep -n "def condicion_atrasado" apps/visitas/consultas_turnos.py`
  - PASA (exit 0, nuevo: —) `T3 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas apps.sitios --keepdb`
  - PASA (exit 0, nuevo: —) `T3 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T3`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_un_solo_renglon_dosis_habitual --keepdb`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_numero_sin_unidad_muestra_error_en_el_renglon --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 150 --subtarea T4`
  - PASA (exit 0, nuevo: —) `T5 [existe] .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [grep-1] grep -n "image: postgres:16" .github/workflows/ci.yml`
  - PASA (exit 1, nuevo: —) `T5 [grep-0] grep -n "secrets\." .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 80 --subtarea T5`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T1: integra despliegue-railway-T1"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T2: integra despliegue-railway-T2"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T3: integra despliegue-railway-T3"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T4: integra despliegue-railway-T4"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T5: integra despliegue-railway-T5"`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.TopeCuerpoMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.CacheControlApiMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 125.9 s
- Veredicto: PASA

## 2026-12-24 17:52 — tarea T7 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 0523c63
- Contrato: modificado y aceptado (79374d8, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_num_proxies_rechaza_faltante_no_ascii_y_fuera_de_rango --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_exige_origen_https_sin_ruta_ni_localhost --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_csrf_trusted_origins_solo_https_sin_comodines --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_allowed_hosts_sin_comodin --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_no_vacia_rechaza_vacio_y_espacios --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_railway_detecta_cualquier_prefijo --keepdb`
  - PASA (exit 0, nuevo: —) `T7 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T7`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 9.0 s
- Veredicto: PASA

## 2026-12-24 18:01 — tarea T8 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 5f6fa89
- Contrato: modificado y aceptado (4809b86, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T8 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test --keepdb`
  - PASA (exit 0, nuevo: —) `T8 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T8`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - FALLA (exit 1, nuevo: —) `commits de la tarea dentro de Puede tocar`
    ```
    T8: tests que fallaban solo en Postgres -> apps/panel/tests/test_cargar_demo.py
    T8: tests que fallaban solo en Postgres -> apps/visitas/tests/test_api.py
    T8: tests que fallaban solo en Postgres -> apps/visitas/tests/test_comandos.py
    ```
- duración: 119.9 s
- Veredicto: FALLA

## 2026-12-25 13:00 — tarea T8 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 7e9ea90
- Contrato: modificado y aceptado (5970899, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T8 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test --keepdb`
  - PASA (exit 0, nuevo: —) `T8 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T8`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 123.9 s
- Veredicto: PASA

## 2026-12-25 13:02 — tarea T13 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 9c97599
- Contrato: modificado y aceptado (5970899, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T13 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_rechaza_formas_abreviadas_de_ip_local --keepdb`
  - PASA (exit 0, nuevo: sí) `T13 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_obligatorias_de_produccion --keepdb`
  - PASA (exit 0, nuevo: —) `T13 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 100 --subtarea T13`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 2.8 s
- Veredicto: PASA

## 2026-12-25 13:10 — tarea T9 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 5a1df39
- Contrato: modificado y aceptado (5970899, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T7: integra despliegue-railway-T7"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T8: integra despliegue-railway-T8"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T13: integra despliegue-railway-T13"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] gh pr checks plan/despliegue-railway`
  - PASA (exit 0, nuevo: —) `T9 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 40 --subtarea T9`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 1.9 s
- Veredicto: PASA

## 2026-12-25 13:15 — tarea T10 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 19bef74
- Contrato: modificado y aceptado (5970899, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_arranca_con_conjunto_valido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_num_proxies --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_num_proxies_invalido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_site_url --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_site_url_invalida --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_csrf_trusted_origins --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_csrf_trusted_origins_invalido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_allowed_hosts_comodin --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_correo_plataforma --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_media_root --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_produccion_usa_cache_en_base_de_datos --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_migrate_de_produccion_sobre_base_vacia_no_falla_el_check --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.DesarrolloEnRailwayTests.test_aborta_con_solo_railway_project_id --keepdb`
  - PASA (exit 1, nuevo: —) `T10 [grep-0] grep -n "\"NUM_PROXIES\": NUM_PROXIES" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T10 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T10 [cmd] gh pr checks plan/despliegue-railway`
  - PASA (exit 0, nuevo: —) `T10 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T10`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 43.9 s
- Veredicto: PASA

## 2026-12-25 13:27 — tarea T11 de 2026-12-14-despliegue-railway.md

- HEAD verificado: f75986b
- Contrato: modificado y aceptado (e4ccf6e, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_nombra_las_variables_obligatorias_y_de_horas --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_cron_una_ejecucion_por_hora --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_env_example_sin_variables_que_nadie_lee --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_solo_el_web_migra_y_monta_el_volumen --keepdb`
  - PASA (exit 0, nuevo: —) `T11 [no-existe] railway.json`
  - PASA (exit 0, nuevo: —) `T11 [existe] .railway/package-lock.json`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "\-\-workers 2 \-\-timeout 120" .railway/railway.ts`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "cronSchedule" .railway/railway.ts`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "createcachetable" .railway/railway.ts`
  - PASA (exit 1, nuevo: —) `T11 [grep-0] grep -n "STORAGE_BACKEND" .env.example`
  - PASA (exit 0, nuevo: —) `T11 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 500 --subtarea T11`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 5.4 s
- Veredicto: PASA

## 2026-12-25 16:26 — tarea T14 de 2026-12-14-despliegue-railway.md

- HEAD verificado: 6103ca5
- Contrato: modificado y aceptado (a370091, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.BaldeLlenoTests.test_balde_lleno_no_intenta_reservar --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_renglon_se_arma_con_la_hoja_de_estilos --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_claves_compuestas_que_ya_ocultaba --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_fuera_de_la_api_no_agrega_cache_control --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_comprueba_num_proxies_con_la_clave_real --keepdb`
  - PASA (exit 0, nuevo: —) `T14 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api apps.productos config --keepdb`
  - PASA (exit 0, nuevo: —) `T14 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 250 --subtarea T14`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; solo las rutas de Puede tocar; plan y recibo excluidos)`
  - PASA (exit 0, nuevo: —) `commits de la tarea dentro de Puede tocar`
- duración: 36.3 s
- Veredicto: PASA

## 2026-12-25 16:38 — todo 2026-12-14-despliegue-railway.md

- HEAD verificado: 015d253
- Contrato: modificado y aceptado (a370091, decisión del usuario)
- Criterios:
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv6_mismo_64_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ThrottleTokenGrupoTests.test_ipv4_mapeadas_distintas_no_comparten_balde --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_datos_sin_conexion_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.CacheCompartidaThrottleTests.test_token_se_cuenta_entre_conexiones --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.CacheCompartidaIngresoTests.test_fallos_contados_en_una_conexion_se_ven_en_otra --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ClavesTests.test_claves_usan_salted_hmac --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_concurrente_no_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_segunda_ventana_tampoco_supera_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_rafaga_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.api.tests.test_limites_despliegue.ReservaTokenTests.test_rafaga_de_token_no_evalua_mas_contrasenas_que_el_cupo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.ReservaAtomicaTests.test_ingreso_correcto_suelta_el_lugar --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_falla_con_demo_admin_en_produccion --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_pasa_sin_usuarios_demo --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_sin_tabla_de_usuarios_no_falla --keepdb`
  - PASA (exit 0, nuevo: sí) `T1 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_checks_demo.UsuariosDemoCheckTests.test_check_lleva_etiqueta_database --keepdb`
  - PASA (exit 1, nuevo: —) `T1 [grep-0] grep -n "hashlib" apps/accounts/limites.py`
  - PASA (exit 0, nuevo: —) `T1 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api --keepdb`
  - PASA (exit 0, nuevo: —) `T1 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 650 --subtarea T1`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_200_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_304_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_respuesta_4xx_lleva_no_store --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_pagina_del_panel_no_cambia_cabeceras --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_login_con_archivo_de_5mb_da_4xx_sin_escribir_a_disco --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_admin_login_con_archivo_grande_da_4xx --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_bajo_el_tope_pasa --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.TopeCuerpoTests.test_post_sin_content_length_con_transfer_encoding_da_411 --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_private_no_store_existente_no_se_toca --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro.FiltroAuditoriaTests.test_claves_por_subcadena_y_sin_mayusculas --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_coordenadas_cookie_sesion_y_telefono --keepdb`
  - PASA (exit 0, nuevo: sí) `T2 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_no_oculta_claves_inocuas --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T2 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T2`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_filtro_solo_muestra_atrasados_con_etiqueta --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_abiertos_y_cerrados_nunca_aparecen --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_combinado_con_empleado --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_aislamiento_entre_empresas --keepdb`
  - PASA (exit 0, nuevo: sí) `T3 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas.tests.test_filtro_atrasado.FiltroAtrasadoTests.test_pendiente_incluye_atrasados --keepdb`
  - PASA (exit 1, nuevo: —) `T3 [grep-0] grep -n "programada_para__lt=hoy" apps/sitios/panel_views.py apps/visitas/panel_views.py`
  - PASA (exit 0, nuevo: —) `T3 [grep-1] grep -n "def condicion_atrasado" apps/visitas/consultas_turnos.py`
  - PASA (exit 0, nuevo: —) `T3 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.visitas apps.sitios --keepdb`
  - PASA (exit 0, nuevo: —) `T3 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T3`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_un_solo_renglon_dosis_habitual --keepdb`
  - PASA (exit 0, nuevo: sí) `T4 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_numero_sin_unidad_muestra_error_en_el_renglon --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos --keepdb`
  - PASA (exit 0, nuevo: —) `T4 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 150 --subtarea T4`
  - PASA (exit 0, nuevo: —) `T5 [existe] .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [grep-1] grep -n "image: postgres:16" .github/workflows/ci.yml`
  - PASA (exit 1, nuevo: —) `T5 [grep-0] grep -n "secrets\." .github/workflows/ci.yml`
  - PASA (exit 0, nuevo: —) `T5 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 80 --subtarea T5`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T1: integra despliegue-railway-T1"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T2: integra despliegue-railway-T2"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T3: integra despliegue-railway-T3"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T4: integra despliegue-railway-T4"`
  - PASA (exit 0, nuevo: —) `T6 [cmd] git log --oneline plan/despliegue-railway | grep -q "T5: integra despliegue-railway-T5"`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.TopeCuerpoMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [grep-1] grep -n "config.middleware.CacheControlApiMiddleware" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T6 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 30 --subtarea T6`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_num_proxies_rechaza_faltante_no_ascii_y_fuera_de_rango --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_exige_origen_https_sin_ruta_ni_localhost --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_csrf_trusted_origins_solo_https_sin_comodines --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_allowed_hosts_sin_comodin --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_no_vacia_rechaza_vacio_y_espacios --keepdb`
  - PASA (exit 0, nuevo: sí) `T7 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_railway_detecta_cualquier_prefijo --keepdb`
  - PASA (exit 0, nuevo: —) `T7 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T7`
  - PASA (exit 0, nuevo: —) `T8 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test --keepdb`
  - PASA (exit 0, nuevo: —) `T8 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 300 --subtarea T8`
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T7: integra despliegue-railway-T7"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T8: integra despliegue-railway-T8"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] git log --oneline plan/despliegue-railway | grep -q "T13: integra despliegue-railway-T13"`
  - PASA (exit 0, nuevo: —) `T9 [cmd] gh pr checks plan/despliegue-railway`
  - PASA (exit 0, nuevo: —) `T9 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 40 --subtarea T9`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_arranca_con_conjunto_valido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_num_proxies --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_num_proxies_invalido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_site_url --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_site_url_invalida --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_csrf_trusted_origins --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_csrf_trusted_origins_invalido --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_con_allowed_hosts_comodin --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_correo_plataforma --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_aborta_sin_media_root --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_produccion_usa_cache_en_base_de_datos --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.EntornoProdTests.test_migrate_de_produccion_sobre_base_vacia_no_falla_el_check --keepdb`
  - PASA (exit 0, nuevo: sí) `T10 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno_prod.DesarrolloEnRailwayTests.test_aborta_con_solo_railway_project_id --keepdb`
  - PASA (exit 1, nuevo: —) `T10 [grep-0] grep -n "\"NUM_PROXIES\": NUM_PROXIES" config/settings/base.py`
  - PASA (exit 0, nuevo: —) `T10 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config --keepdb`
  - PASA (exit 0, nuevo: —) `T10 [cmd] gh pr checks plan/despliegue-railway`
  - PASA (exit 0, nuevo: —) `T10 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 350 --subtarea T10`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_nombra_las_variables_obligatorias_y_de_horas --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_cron_una_ejecucion_por_hora --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_env_example_sin_variables_que_nadie_lee --keepdb`
  - PASA (exit 0, nuevo: sí) `T11 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_solo_el_web_migra_y_monta_el_volumen --keepdb`
  - PASA (exit 0, nuevo: —) `T11 [no-existe] railway.json`
  - PASA (exit 0, nuevo: —) `T11 [existe] .railway/package-lock.json`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "\-\-workers 2 \-\-timeout 120" .railway/railway.ts`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "cronSchedule" .railway/railway.ts`
  - PASA (exit 0, nuevo: —) `T11 [grep-1] grep -n "createcachetable" .railway/railway.ts`
  - PASA (exit 1, nuevo: —) `T11 [grep-0] grep -n "STORAGE_BACKEND" .env.example`
  - PASA (exit 0, nuevo: —) `T11 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 500 --subtarea T11`
  - PASA (exit 0, nuevo: —) `T12 [cmd] git log --oneline plan/despliegue-railway | grep -q "T11: integra despliegue-railway-T11"`
  - PASA (exit 0, nuevo: —) `T12 [cmd] git log --oneline plan/despliegue-railway | grep -q "T14: integra despliegue-railway-T14"`
  - PASA (exit 0, nuevo: —) `T12 [cmd] gh pr checks plan/despliegue-railway`
  - PASA (exit 0, nuevo: —) `T12 [cmd] py -3 .claude/hooks/pendientes.py --etiqueta despliegue --json | py -3 -c "import json,sys; d=json.load(sys.stdin); n=sum(1 for p in d['abiertos'] if p['severidad'] in ('bloqueante','importante')); print(n); sys.exit(1 if n else 0)"`
  - PASA (exit 0, nuevo: sí) `T13 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_site_url_rechaza_formas_abreviadas_de_ip_local --keepdb`
  - PASA (exit 0, nuevo: sí) `T13 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_entorno.ValidadoresTests.test_variables_obligatorias_de_produccion --keepdb`
  - PASA (exit 0, nuevo: —) `T13 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 100 --subtarea T13`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts.tests.test_limites_despliegue.BaldeLlenoTests.test_balde_lleno_no_intenta_reservar --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.productos.tests.test_formulario_dosis.RenglonDosisTests.test_renglon_se_arma_con_la_hoja_de_estilos --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_registro_despliegue.FiltroDespliegueTests.test_oculta_claves_compuestas_que_ya_ocultaba --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_middleware_despliegue.CacheControlApiTests.test_fuera_de_la_api_no_agrega_cache_control --keepdb`
  - PASA (exit 0, nuevo: sí) `T14 [test] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test config.tests.test_documentacion_despliegue.DocumentacionDespliegueTests.test_guia_comprueba_num_proxies_con_la_clave_real --keepdb`
  - PASA (exit 0, nuevo: —) `T14 [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test apps.accounts apps.api apps.productos config --keepdb`
  - PASA (exit 0, nuevo: —) `T14 [cmd] bash .claude/hooks/presupuesto.sh . '<commit_base>' 250 --subtarea T14`
  - PASA (exit 0, nuevo: —) `cierre global [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py check`
  - PASA (exit 0, nuevo: —) `cierre global [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py makemigrations --check --dry-run`
  - PASA (exit 0, nuevo: —) `cierre global [cmd] PYTHONIOENCODING=utf-8 DJANGO_ENV=development ./venv/Scripts/python.exe manage.py test --keepdb`
  - PASA (exit 0, nuevo: —) `cierre global [cmd] ./venv/Scripts/python.exe -m ruff check .`
  - PASA (exit 0, nuevo: —) `versionados limpios (sin cambios versionados; modificados y sin seguimiento; se excluyen docs/planes, estado, bitácora, decisiones y metodo)`
- Omitido (no toca .claude/, docs/plantilla-plan.md): `py -3 -m pytest .claude/hooks -q`
- duración: 471.2 s
- Veredicto: PASA

