# SilverSkill AI

SilverSkill is a lean Django MVP for connecting retired professionals with clients who need trusted expertise.

Live prototype:

[https://vercel-deploy-rho-seven.vercel.app](https://vercel-deploy-rho-seven.vercel.app)

## What Works

- User signup and login
- Retiree profile creation
- Service listing creation
- Browse/search/filter services
- Request-based hiring flow
- Admin approval for profiles and services
- SQLite database for local MVP launch
- Django REST endpoint for approved services
- Demo seed command with 5 retirees and 10 services

## Documentation

- [Product Document](docs/PRODUCT.md)
- [Architecture](docs/ARCHITECTURE.md)
- [API Reference](docs/API.md)
- [Admin Guide](docs/ADMIN_GUIDE.md)
- [Launch Plan](docs/LAUNCH_PLAN.md)
- [Vercel Deployment](docs/VERCEL_DEPLOYMENT.md)

## Run Locally

```powershell
$env:PYTHONPATH = "$PWD\vendor"
& "C:\Users\PRAJWAL HK\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" manage.py runserver 127.0.0.1:8000
```

Open:

```text
http://127.0.0.1:8000
```

## Useful Commands

```powershell
$env:PYTHONPATH = "$PWD\vendor"
& "C:\Users\PRAJWAL HK\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" manage.py migrate
& "C:\Users\PRAJWAL HK\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" manage.py seed_demo
& "C:\Users\PRAJWAL HK\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" manage.py createsuperuser
```

Demo retiree password:

```text
demo12345
```

## Deploy

Use Vercel for the prototype deployment:

```powershell
cmd /c npx vercel --prod --yes
```

`vercel.json` and `api/index.py` are included. The Vercel prototype uses `/tmp/silverskill.sqlite3`, runs migrations on cold start, and seeds demo data automatically.

## Contact

Founder/contact email: hkprajwal78@gmail.com
