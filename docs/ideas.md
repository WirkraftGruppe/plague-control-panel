# Ideas de Detach (plague-control-panel)

<!--
Hoja de ruta que lee el panel de proyectos. Una línea por idea; dos espacios de sangría = rama hija.
  - [id] Título → plan: slug            (o → planes: slug-a, slug-b)
  - [id] Título — nota libre            (idea todavía sin plan)
  - ... — rechazada AAAA-MM-DD: motivo  (descartada por decisión del usuario)
  - ... — cerrada AAAA-MM-DD: motivo    (el usuario la da por terminada aunque el plan no cierre solo)
Los estados no se escriben: el panel los calcula con los planes y sus recibos.
-->

- [base] Base del proyecto y seguridad
  - [esqueleto] Esqueleto del proyecto Django → planes: esqueleto, hallazgos-esqueleto, hosts-espacios
  - [acceso] Acceso cerrado y límites de ingreso → planes: autenticacion, limites-ingreso
  - [multiempresa] Aislamiento por empresa en una sola base → plan: multiempresa
  - [nombre-empresa] NOMBRE_EMPRESA obligatoria en producción → plan: nombre-empresa-prod
- [dominio] Sitios, puntos de control y visitas
  - [modelos] Modelos de dominio y acciones del admin → planes: modelos-dominio, auditoria-dominio, acciones-sitio
  - [visitas] Registro de visitas → planes: visitas, visitas-auditoria, historial-revert
  - [puntos-control] Puntos de control con QR y planos → planes: puntos-control, cierre-puntos, correcciones-p31, auditoria-p31
  - [flujo-sitio] Flujo desde el sitio, con vencimiento por punto y turnos → plan: flujo-sitio — cerrada 2026-10-20: fusionado con el FALLA de T10 a la vista, aceptado sin cambios (P-flujo-sitio-10)
  - [ajustes-flujo] Ajustes de flujo-sitio → plan: ajustes-flujo
  - [catalogo-stock] Servicios editables y productos con stock → plan: catalogo-stock
- [panel] Panel de gestión para administradores
  - [panel-base] Panel de gestión /panel/ → plan: panel
  - [robustez-panel] Robustez del panel → plan: robustez-panel
  - [diseno-panel] Rediseño visual y de navegación → plan: diseno-panel
  - [ficha-sitio] Ficha del sitio con el trabajo hecho → plan: ficha-sitio-trabajo-hecho
- [api-app] API y soporte para la app del operario
  - [api-movil] API móvil de empleados y su contrato → planes: api-movil, contrato-app
  - [app-operario] Lo que pidió la app del operario → planes: ajustes-api-app-base, soporte-app-operario
  - [sin-conexion] Trabajo sin conexión → plan: trabajo-sin-conexion
  - [coordinacion] Coordinación entre operarios y carga de productos → plan: coordinacion-operarios
- [robustez] Robustez previa al lanzamiento → planes: robustez-datos, robustez-listados
- [sitio-demo] Sitio público y demostración
  - [sitio-publico] Sitio público y su separación del producto → planes: sitio-publico, separacion-web
  - [demo] Demo para el cliente → planes: demo-cliente, demo-portatil
- [pendientes] Limpieza de pendientes
  - [triage] Triage y saneamiento de pendientes → planes: saneamiento, triage, triage-2026-10-07
  - [menores] Menores abiertos de fotos, worktrees y plantilla → plan: menores-abiertos
- [lanzamiento] Lanzamiento
  - [despliegue] Despliegue en Railway — incluye el cron de cerrar_visitas_abiertas
  - [app-movil] App móvil del operario (expo) — después del despliegue
- [metodo] Método de trabajo
  - [paralelismo] Paralelismo con worktrees y herramientas de plan → planes: paralelismo, herramientas-plan
  - [protocolo] Protocolo de decisiones → plan: protocolo-decisiones
  - [metodo-v2] Método v2 y suite más rápida → planes: metodo-v2, acelerar-tests
  - [ids-subtarea] Ids de subtarea con letra — P-coordinacion-operarios-8
