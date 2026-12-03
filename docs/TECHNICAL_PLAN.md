# Technical Implementation Plan

## Architecture
Start with a modular monolith: React/Vite client, Django REST Framework API, PostgreSQL, and an optional LLM provider. Keep AI orchestration in a dedicated module. Add background jobs and vector search only when product usage justifies them.

## Stack
- Frontend: React 18, Vite, plain CSS, lucide-react.
- Backend: Python 3.12+, Django 5.1+, Django REST Framework.
- Data: SQLite for quick local development; PostgreSQL for shared environments.
- AI: OpenAI-compatible chat completions API, configured only through environment variables.
- Deployment: Docker Compose for local development; production hosting selected after security review.

## Current modules
- accounts: registration, token login/logout, current-user endpoint.
- conversations: conversation CRUD and message exchange.
- memories: user-created pending memories, approval and rejection.
- moods: private mood records.
- journal: private journal records.
- insights: activity counts and recent mood history.
- privacy: JSON export and account deletion.

## Data isolation
All user-owned viewsets scope querysets to request.user. Conversation message endpoints resolve the conversation through that scoped queryset. Add automated cross-user access tests before deployment.

## AI flow
1. Authenticate the request and validate message length.
2. Load recent conversation history and approved memories for that user only.
3. Send minimum necessary context to the provider.
4. Store the assistant response.
5. Handle provider timeouts without losing the user message.

## Security and privacy backlog
- Replace development token auth with an appropriately configured production authentication/session strategy.
- Enforce HTTPS, secure cookies where applicable, strong secret management, and database encryption/backups.
- Add account deletion confirmation/re-authentication and asynchronous deletion verification.
- Add audit logging, monitoring, abuse controls, and provider data-processing review.
- Add tested crisis response pathways and location-appropriate resources.
- Review Indian DPDP obligations and other launch-market privacy laws.
- Conversation imports are out of MVP scope until third-party data rights, consent, minimisation, retention, and deletion are reviewed.

## Local setup
1. Install Python dependencies from backend/requirements.txt.
2. Copy backend/.env.example to backend/.env and set a random DJANGO_SECRET_KEY.
3. Run python manage.py migrate and python manage.py runserver from backend/.
4. Install frontend dependencies and run npm run dev from frontend/.
5. Add OPENAI_API_KEY only if live model responses are desired. Without it, the API uses a demo response.

## Verification
Run Django checks and tests, run npm run build, test registration/login/chat/memory/mood/journal/export/delete, verify cross-user isolation, and perform security and safety reviews before any public launch.
