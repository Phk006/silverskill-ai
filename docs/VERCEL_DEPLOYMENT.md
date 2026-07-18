# Vercel Deployment

Production prototype:

```text
https://vercel-deploy-rho-seven.vercel.app
```

## Deploy Command

```powershell
cmd /c npx vercel --prod --yes
```

## Important Files

- `vercel.json`: routes all traffic to the Python serverless function.
- `api/index.py`: initializes Django, runs migrations, seeds demo data, and exposes the WSGI app.
- `requirements.txt`: Python dependencies.

## Environment Variables

```text
DJANGO_SETTINGS_MODULE=core.settings
DEBUG=0
ALLOWED_HOSTS=.vercel.app,localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=https://*.vercel.app
OPENAI_API_KEY=<optional>
```

## Production Warning

The Vercel demo database is temporary. For real usage, connect PostgreSQL through Neon, Supabase, Railway, or Render.
