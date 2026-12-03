# Mindspace AI

**Understand yourself. One conversation at a time.**

Mindspace AI is a personal AI wellness and self-reflection companion for young adults. The MVP combines a conversational companion, persistent chat history, user-approved memories, mood check-ins, private journaling, activity insights, and data export/deletion.

> Mindspace AI is a wellness and reflection companion, not a diagnostic tool, therapist, or substitute for professional mental healthcare.

## Stack

- Frontend: React 18 + Vite
- Backend: Django 5 + Django REST Framework
- Database: SQLite for local quickstart; PostgreSQL supported through DATABASE_URL
- AI: optional OpenAI-compatible chat completions integration
- Local services: Docker Compose

## Repository layout

- frontend/: companion UI and client API helper
- backend/config/: Django project configuration
- backend/core/: conversations, messages, memories, moods, journal, insights, privacy endpoints
- docs/PRODUCT.md: product requirements and scope
- docs/TECHNICAL_PLAN.md: architecture, data isolation, setup, and security backlog
- .github/workflows/ci.yml: frontend build and backend checks

## Quick start

### 1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Set DJANGO_SECRET_KEY to a long random value in .env
python manage.py migrate
python manage.py runserver
```

The API runs at http://127.0.0.1:8000/api.

### 2. Frontend

In a second terminal:

```bash
cd frontend
npm install
cp .env.example .env
npm run dev
```

Open http://localhost:5173.

### 3. Enable live AI responses

Set OPENAI_API_KEY in backend/.env. OPENAI_MODEL defaults to gpt-4o-mini. Without a key, the companion returns a clearly labelled demo-mode response.

### 4. Docker

Copy backend/.env.example to backend/.env, set a strong DJANGO_SECRET_KEY, then run:

```bash
docker compose up --build
```

## Main API routes

- POST /api/auth/register/
- POST /api/auth/login/
- POST /api/auth/logout/
- GET /api/auth/me/
- GET/POST /api/conversations/
- POST /api/conversations/{id}/messages/
- GET/POST /api/memories/
- POST /api/memories/{id}/approve/
- POST /api/memories/{id}/reject/
- GET/POST /api/moods/
- GET/POST /api/journal/
- GET /api/insights/
- GET /api/privacy/export/
- POST /api/privacy/delete-account/

Authenticated endpoints use DRF token authentication. User-owned querysets are scoped to the authenticated account.

## Product principles

- Persistent memories require user approval.
- Clearly distinguish user statements from AI-generated hypotheses.
- Journals and mood records are private.
- Users can export and delete their data.
- No diagnosis, manipulative engagement, or sale of sensitive conversations.
- Crisis language receives supportive guidance, but the application is not an emergency service.

## Status and release warning

This is an MVP foundation, not a production-ready mental healthcare service. Before public launch, complete dependency installation and CI verification, cross-user access tests, security review, privacy/legal review, safety evaluation, provider data-processing review, backups, monitoring, and account-deletion verification. Conversation imports and WhatsApp/Instagram analysis are intentionally out of scope for this MVP.
