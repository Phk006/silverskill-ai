# SilverSkill Deployment

This MVP is a Django app using SQLite locally. For a public clean URL, deploy it to Render or Railway first, then attach a custom domain.

## Local Preview

```powershell
$env:PYTHONPATH = "$PWD\vendor"
& "C:\Users\PRAJWAL HK\.cache\codex-runtimes\codex-primary-runtime\dependencies\python\python.exe" manage.py runserver 127.0.0.1:8000
```

Then visit:

```text
http://127.0.0.1:8000
```

## Public Hosting on Vercel

Deploy:

```powershell
cmd /c npx vercel --prod --yes
```

The included `vercel.json` routes the full Django backend through `api/index.py`.

For a real AI model, add this Vercel environment variable:

```text
OPENAI_API_KEY=<your-key>
```

Without that key, the chatbot still works through the built-in SilverSkill assistant logic.

## Public Hosting on Render

1. Push this folder to GitHub.
2. Create a new Render Web Service.
3. Use the included `render.yaml`, or set:

```text
Build command: pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate
Start command: gunicorn core.wsgi:application
```

4. Add environment variables:

```text
DEBUG=0
SECRET_KEY=<generate-a-long-secret>
ALLOWED_HOSTS=<your-render-domain>,<your-custom-domain>
```

5. After deploy, run:

```text
python manage.py createsuperuser
python manage.py seed_demo
```

## Database Upgrade

Start with SQLite for local testing. Move to PostgreSQL before serious public usage, especially once real users and service requests arrive.

Payments should wait until the request flow is validated. Add Stripe Connect, Razorpay Route, or another marketplace payout provider later.
