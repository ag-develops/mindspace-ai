# Mindspace AI

**Understand yourself. One conversation at a time.**

Mindspace AI is a personal AI wellness and self-reflection companion for young adults. The MVP combines conversational support, user-approved memory, mood check-ins, private journaling, and reflective insights.

> Mindspace AI is a wellness and reflection product, not a diagnostic tool or a substitute for professional mental healthcare.

## Repository layout

The complete runnable MVP bundle is available in the project handoff ZIP supplied in this conversation. Extract it and use the included README for the full frontend/backend source and local run instructions.

The intended stack is React + Vite, Django REST Framework, PostgreSQL, optional LLM provider configured through environment variables, and Docker Compose.

## Product principles
- User-approved persistent memory only
- Clear distinction between user statements and AI-generated hypotheses
- Private journals and mood records
- User-controlled export and deletion
- No diagnosis, manipulative engagement, or sale of sensitive conversations

## MVP scope
1. Authentication and protected user data
2. AI companion with persistent conversation history
3. User-approved personal memories
4. Mood check-ins and journaling
5. Evidence-backed personal reflections
6. Privacy, export, and deletion controls

## Local development

See the mindspace-ai-mvp.zip handoff artifact for the complete application source. Do not commit .env files or API keys. Start from the provided .env.example files.

## Status

Initial repository bootstrap. The full application requires local dependency installation, database setup, integration testing, and security/safety review before public deployment.
