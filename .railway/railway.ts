// Infraestructura de Detach en Railway: web, cron, Postgres y volumen.
// Railway no lo lee al desplegar: lo aplica el usuario con `railway config apply`
// (ver docs/despliegue.md). Sin secretos ni datos de contacto en este archivo.
import {
  defineRailway,
  github,
  postgres,
  preserve,
  project,
  service,
  volume,
} from "railway/iac";

const REPOSITORIO = github("WirkraftGruppe/plague-control-panel", { branch: "main" });

export default defineRailway(() => {
  const base = postgres("Postgres");
  const media = volume("media");

  const web = service("web", {
    source: REPOSITORIO,
    build: {
      builder: "RAILPACK",
      buildCommand: "python manage.py collectstatic --noinput",
    },
    deploy: {
      preDeployCommand: [
        "python manage.py migrate --noinput && python manage.py createcachetable",
      ],
      startCommand:
        "gunicorn config.wsgi --bind 0.0.0.0:$PORT --workers 2 --timeout 120",
      restartPolicyType: "ON_FAILURE",
      restartPolicyMaxRetries: 3,
    },
    env: {
      DJANGO_ENV: "production",
      DATABASE_URL: base.env.DATABASE_URL,
      SECRET_KEY: { generator: "${{secret(64)}}", isSealed: true },
      ALLOWED_HOSTS: "${{RAILWAY_PUBLIC_DOMAIN}}",
      CSRF_TRUSTED_ORIGINS: "https://${{RAILWAY_PUBLIC_DOMAIN}}",
      SITE_URL: "https://${{RAILWAY_PUBLIC_DOMAIN}}",
      NUM_PROXIES: "1",
      MEDIA_ROOT: "/data/media",
      CORREO_PLATAFORMA: preserve(),
    },
    volumeMounts: { "/data": media },
  });

  const cron = service("cerrar-visitas", {
    source: REPOSITORIO,
    build: { builder: "RAILPACK" },
    deploy: {
      startCommand: "python manage.py cerrar_visitas_abiertas",
      cronSchedule: "0 * * * *",
      restartPolicyType: "NEVER",
    },
    env: {
      DJANGO_ENV: "production",
      DATABASE_URL: base.env.DATABASE_URL,
      // Propia y no una referencia a la del web: conviene no referenciar una variable
      // sellada, y el comando no firma nada (solo la exige el arranque).
      SECRET_KEY: { generator: "${{secret(64)}}", isSealed: true },
      ALLOWED_HOSTS: web.env.ALLOWED_HOSTS,
      CSRF_TRUSTED_ORIGINS: web.env.CSRF_TRUSTED_ORIGINS,
      SITE_URL: web.env.SITE_URL,
      NUM_PROXIES: web.env.NUM_PROXIES,
      MEDIA_ROOT: web.env.MEDIA_ROOT,
      CORREO_PLATAFORMA: web.env.CORREO_PLATAFORMA,
    },
  });

  return project("detach", { resources: [base, media, web, cron] });
});
