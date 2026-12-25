# Despliegue en Railway

Guía para crear desde cero una instancia de Detach en Railway. Nada se ejecuta solo: cada paso lo hacés vos desde tu cuenta. Los comandos `python manage.py …` marcados "en el servicio" se corren en la consola del servicio web (`railway ssh`).

La infraestructura está descrita en `.railway/railway.ts`:

| Recurso | Qué hace |
|---|---|
| `web` | `collectstatic` en el build; `migrate` y `createcachetable` antes de cada despliegue; `gunicorn` con 2 workers y timeout de 120 s; reinicio ante fallas; volumen en `/data` |
| `cerrar-visitas` | cron que corre `cerrar_visitas_abiertas` una vez por hora; sin volumen ni migraciones |
| `Postgres` | base de datos |
| `media` | volumen de fotos, planos y logos |

Railway **no lee `.railway/` al desplegar**: los cambios de ese archivo se aplican con la CLI (paso 3). Los servicios toman el código de la rama `main`, y Python sale de `.python-version`.

## 1. Antes de empezar
1. Tené una cuenta de Railway con acceso al repositorio de GitHub, y el código en `main`.
2. Instalá Node 22 o posterior y la CLI de Railway 5.42.1 o posterior.
3. Si vas a reutilizar una base que ya existía (en una instancia nueva la base está vacía y salteás este punto), corré contra ella, antes de desplegar:
   ```bash
   DJANGO_ENV=development DATABASE_URL=<url de esa base> python manage.py showmigrations sitios visitas
   ```
   Si aparece `0008_ubicacion_fijada_y_precision`, pará: esa base tiene un esquema anterior a las migraciones actuales y no se puede migrar.
4. Si esa base tiene usuarios `demo-*`, borralos: con `DEBUG=False`, el control `accounts.E001` aborta `migrate`.

## 2. Variables
Las de producción ya están en `.railway/railway.ts`; la única que cargás a mano es `CORREO_PLATAFORMA`. Si falta una obligatoria o es inválida, el arranque aborta con un `ImproperlyConfigured` que la nombra.

| Variable | Obligatoria | Ejemplo | Efecto |
|---|---|---|---|
| `DJANGO_ENV` | sí | `production` | elige los settings; con `development` en Railway el arranque aborta |
| `SECRET_KEY` | sí | la genera Railway | firma sesiones y tokens; cada servicio tiene la suya |
| `DATABASE_URL` | sí | `${{Postgres.DATABASE_URL}}` | base de datos |
| `ALLOWED_HOSTS` | sí | `app.example.com` | hosts que atiende Django |
| `CSRF_TRUSTED_ORIGINS` | sí | `https://app.example.com` | orígenes aceptados en los formularios |
| `SITE_URL` | sí | `https://app.example.com` | origen que se graba en los QR |
| `NUM_PROXIES` | sí | `1` | proxies delante de Django (1 a 5); paso 6 |
| `CORREO_PLATAFORMA` | sí | `operaciones@example.com` | tu contacto, que va en el User-Agent de Nominatim |
| `MEDIA_ROOT` | sí | `/data/media` | carpeta de archivos, dentro del volumen |
| `ATRASO_MAXIMO_APP_HORAS` | no (72) | `96` | atraso máximo de lo que manda la app tras trabajar sin conexión; lo más viejo se rechaza y se carga a mano. Va en `web` |
| `VISITA_ABIERTA_TOPE_HORAS` | no (36) | `48` | horas desde la apertura tras las que se cierra una visita aunque tenga actividad; mínimo 16. Va en `cerrar-visitas` y en `web` |
| `ATRASO_MAXIMO_HORAS` | no (168) | `240` | atraso máximo de la carga manual del panel. Va en `web` |
| `DISTANCIA_MAXIMA_M` | no (300) | `200` | metros a partir de los cuales un escaneo marca incidencia (50 a 5000). Va en `web` |

Las horas son enteros entre 1 y 8760. Para cambiar una opcional, agregala al `env` del servicio en `.railway/railway.ts` y aplicá. Si preferís cargarla en el panel, comprobá en `railway config plan` que no proponga quitarla.

## 3. Crear el proyecto y aplicar la infraestructura
1. Iniciá sesión y creá un proyecto **vacío**, y vinculalo a tu copia del repositorio:
   ```bash
   railway login
   railway init
   railway link
   ```
2. Instalá la dependencia del archivo y revisá qué se va a hacer:
   ```bash
   (cd .railway && npm ci)
   railway config plan
   ```
   En un proyecto nuevo todo tiene que ser **altas y 0 bajas**. Si aparece una baja, pará y no apliques.
3. Aplicá:
   ```bash
   railway config apply
   ```
4. El primer despliegue **falla a propósito** (ya en el build, porque `collectstatic` carga los settings): todavía no hay dominio ni `CORREO_PLATAFORMA`. Seguí con los puntos 5 a 7.
5. En el servicio `web`: `Settings` -> `Networking` -> `Generate Domain`. De ahí salen `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS` y `SITE_URL`.
6. En las variables del servicio `web`, definí `CORREO_PLATAFORMA` con tu correo. El archivo no lo contiene y lo conserva al volver a aplicar.
7. Volvé a desplegar `web` y después `cerrar-visitas`.
8. En el registro del pre-deploy de `web`, comprobá que corrieron `migrate` y `createcachetable` (crea la tabla de la caché que usan los límites de ingreso). El pre-deploy corre en un contenedor aparte, sin volumen; si falla, el despliegue no sigue.

En aplicaciones posteriores, mirá siempre el plan antes: si propone cambiar una `SECRET_KEY` ya generada o borrar algo, pará.

**Cron.** En el registro de `cerrar-visitas` tiene que haber una ejecución por hora que termina con `Visitas cerradas por sistema: N`. El horario es UTC, el mínimo entre ejecuciones es de 5 minutos, el proceso tiene que terminar solo y, si la ejecución anterior sigue corriendo, Railway saltea la nueva.

**Volumen.** Cada servicio admite uno solo; con volumen no hay réplicas y cada redespliegue tiene un corte breve. Si la imagen no corre como root puede haber problemas de permisos (`RAILWAY_RUN_UID=0`): la subida de un plano (paso 7) es la comprobación.

## 4. Primer usuario y primera empresa
1. En el servicio: `python manage.py createsuperuser`. Crea el usuario `plataforma`, sin empresa y el único con acceso a `/admin/`.
2. Entrá a `/admin/` y creá la primera `Empresa` (nombre; logo y correo son opcionales). Anotá su id, que aparece en la dirección al editarla. Arranca con el catálogo de servicios y productos vacío.
3. En el servicio, creá su administrador (pide la contraseña dos veces, de 12 caracteres como mínimo):
   ```bash
   python manage.py crear_usuario <usuario> --rol administrador --empresa <id>
   ```
4. Ese administrador carga desde `/panel/` a los demás usuarios de su empresa.

## 5. Dominio definitivo
Hacelo **antes de imprimir los QR**: los ya impresos siguen apuntando al dominio viejo.
1. Agregá tu dominio propio al servicio `web` y configurá el DNS. Los pasos no están comprobados en esta guía: seguí la documentación de Railway (se espera que sea en `Settings` -> `Networking`).
2. En `.railway/railway.ts`, cambiá `ALLOWED_HOSTS` por el dominio (`app.example.com`) y `CSRF_TRUSTED_ORIGINS` y `SITE_URL` por el origen literal (`https://app.example.com`). `cerrar-visitas` los toma por referencia.
3. `railway config plan`, revisá y `railway config apply`.

## 6. Comprobar `NUM_PROXIES` (antes de compartir la instancia)
Railway no garantiza una cantidad fija de saltos en `X-Forwarded-For`. Se arranca con `1` y se comprueba en la instancia real.

Cómo cuenta la aplicación (`apps/accounts/red.py`): con `NUM_PROXIES=N` toma la IP número N contando **desde la derecha** de `X-Forwarded-For`; si hay menos de N entradas, usa la IP de la conexión. Con `1` es la última.

El ingreso se bloquea a los 20 intentos fallidos por IP en una ventana de 15 minutos. Usá un usuario **inexistente y distinto en cada intento**, para no chocar antes con el cupo por usuario.

**La ventana de 15 minutos es fija**, no corre desde tu primer intento: cambia a los minutos `:00`, `:15`, `:30` y `:45` de cada hora. Empezá cada comprobación apenas pasado uno de ellos. Si no llegás a terminarla antes del siguiente, repetila sin cambiar el valor.

`curl` y el navegador tienen que salir por la misma versión de IP: acá se usa IPv4 (`curl -4`; en la red A, el navegador sin IPv6).

### Comprobación directa (primero)
Mira qué IP contó la aplicación.

1. Desde una red A, averiguá tu IPv4 pública:
   ```bash
   curl -4 -s https://api.ipify.org
   ```
2. Desde la misma red, hacé un ingreso fallido mandando un `X-Forwarded-For` inventado. Tiene que responder `200`:
   ```bash
   U=https://<tu dominio>/panel/ingresar/
   curl -4 -s -c cookies.txt -o /dev/null $U
   TOKEN=$(grep csrftoken cookies.txt | cut -f7)
   curl -4 -s -b cookies.txt -o /dev/null -w "%{http_code}\n" -H "Referer: $U" -H "X-Forwarded-For: 203.0.113.7" -d "csrfmiddlewaretoken=$TOKEN&username=prueba-nueva&password=incorrecta" $U
   ```
3. Dentro de la misma ventana, en el servicio `web`, reemplazá `TU_IP` por la del punto 1:
   ```bash
   python manage.py shell -c 'import time; from django.core.cache import cache; from apps.accounts.limites import _hash, grupo_de_ip; print(cache.get("ingreso:ip:%s:%d:0" % (_hash(grupo_de_ip("TU_IP")), time.time() // 900)))'
   ```

Con `1`, el valor es correcto: la aplicación contó tu IP. Con `None`, es incorrecto: probá el siguiente valor entre 1 y 5 (editá `NUM_PROXIES` en `.railway/railway.ts`, aplicá y repetí desde el punto 2). Si ninguno da `1`, no compartas la instancia.

### Confirmación (después, en una ventana nueva)
1. **Valor bajo.** Desde la red A, fallá 20 veces en `/panel/ingresar/`; el intento 21 tiene que responder "Demasiados intentos fallidos". Si no se bloquea, o cambió la ventana en el medio (repetí en la siguiente) o el valor es incorrecto (volvé a la comprobación directa). Enseguida, desde otra red B (datos móviles), intentá ingresar. Si B también está bloqueada, todos comparten IP o el valor es demasiado alto: volvé a la comprobación directa.
2. **Valor alto.** Con A todavía bloqueada, repetí desde A los comandos del punto 2 de la comprobación directa. Ahora tienen que responder `429`. Con `200` se destrabó con la IP inventada: volvé a la comprobación directa.

Si cambiás el valor, repetí todo en una ventana nueva. Si no lográs que pasen la comprobación directa y las dos pruebas, no compartas la instancia.

## 7. Comprobaciones posteriores
1. Ingresá a `/panel/` con el administrador.
2. Creá un sitio de prueba.
3. Subí un plano al sitio y comprobá que se ve. Volvé a desplegar `web` y comprobá que sigue ahí (volumen).
4. Creá un punto, bajá su etiqueta QR y escaneala: tiene que abrir `https://<tu dominio>/q/…`.
5. Comprobá que `/admin/` deja entrar al usuario `plataforma` y no al administrador.
6. Creá un empleado e ingresá desde la app.

## 8. Respaldo
Railway permite backups de volúmenes, incluido el de Postgres: manuales y programados (diario, semanal, mensual), con restauración en el lugar o en un servicio nuevo. En el plan Pro la base trae los programados activos; en otros planes, activalos o comprobá si están disponibles. Hacelo para `Postgres` **y** para `media`, y probá una restauración. Borrar un volumen borra sus backups.

### Respaldo por comando y comandos que recorren toda la base
Los modelos de empresa tienen una guardia que lanza `ConsultaSinEmpresa` al listar sin acotar por empresa, y fallan cerrado:
- `dumpdata` va siempre con `--all` (usa el manager sin guardia); sin `--all` falla. Este comando escribe fuera del volumen de media:
  ```bash
  python manage.py dumpdata --all --natural-foreign --exclude sessions --exclude token_blacklist --exclude contenttypes --exclude auth.permission -o /tmp/respaldo.json
  ```
- **Advertencia:** el archivo tiene datos personales y hashes de contraseñas. Va cifrado, no se deja en el contenedor y se borra al bajarlo. El respaldo recomendado sigue siendo el de Postgres.
- No uses `sin_filtro_empresa()` ni `Modelo.todos` en `manage.py shell` de producción para consultas sueltas.
- Los comandos de `django-simple-history` que recorren todos los registros (`clean_duplicate_history --auto`, `populate_history`) fallan con la guardia. Si hace falta correrlos, envolvelos en `with sin_filtro_empresa():` (`apps.empresas.consultas`), por ejemplo desde un comando propio.

## 9. Volver atrás un despliegue
1. Antes de cada despliegue con migraciones, hacé un backup de Postgres.
2. En el menú del despliegue anterior, elegí `Rollback`: vuelve a desplegar ese código.
3. **No cuentes con que revierta la base de datos.** Si el despliegue corrió migraciones que el código anterior no admite, restaurá el backup previo.
4. La advertencia anterior sobre `sitios.0005` (no se revertía con más de un sitio, P-puntos-control-6) era de una migración que ya no existe: las migraciones se rehicieron y `sitios` arranca en `0001_initial`.

## 10. Por qué `cargar_demo` no corre sobre Postgres
`cargar_demo` solo corre con `DEBUG`, `DJANGO_ENV=development` y SQLite (decisión 2026-10-06 en `docs/decisiones.md`): con una `DATABASE_URL` de producción sembraría un administrador con clave pública, y una base "local" por HOST no se puede asegurar. En Railway, `DJANGO_ENV=production` y `DEBUG=False`, por lo que el comando se niega. Una instancia alojada queda sin datos de demo; mostrarlos ahí requiere una decisión nueva tuya (P-demo-cliente-3).
