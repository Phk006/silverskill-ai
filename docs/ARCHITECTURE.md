# SilverSkill Architecture

## Stack

- Backend: Django
- API: Django REST Framework
- Frontend: Django templates with Tailwind CDN
- Database: SQLite for prototype
- Hosting: Vercel serverless Python function

## Django Apps

- `users`: custom user model with `is_retiree`.
- `profiles`: retiree profile, skills, bio, approval status.
- `services`: service listings, browse/search views, API serializers.
- `service_requests`: client request forms and request tracking.
- `assistant`: chatbot message storage and initiative-specific answer logic.
- `core`: project settings, URL routing, WSGI.

## Main User Flow

1. Retiree signs up.
2. Retiree creates a profile.
3. Admin approves the profile.
4. Retiree adds services.
5. Admin approves services.
6. Client browses services.
7. Client sends a request.
8. Retiree follows up with the client.

## Prototype Database Note

The Vercel prototype uses SQLite in `/tmp`, which is suitable for a demo but not durable enough for production. Move to PostgreSQL before onboarding real users.
