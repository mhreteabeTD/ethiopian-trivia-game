# Ethiopian Celebrity Trivia

Telegram Mini App trivia game focused on Ethiopian celebrities. Bilingual (Amharic primary, English secondary).

## Stack

- **Frontend**: React (Vite) + Telegram Web App SDK — Vercel
- **Backend**: Python FastAPI + WebSockets — Render
- **Bot**: python-telegram-bot v20+
- **Database**: SQLite + SQLAlchemy

## Project structure

```
├── bot/           Telegram bot (/start → Mini App)
├── backend/       FastAPI API + WebSocket
├── frontend/      React Mini App
├── games/         Plugin-style game modules
├── assets/        Celebrity and mashup images
└── data/          Shared celebrity JSON
```

## Environment variables

Copy `.env.example` to `.env` at the repo root:

| Variable | Used by | Description |
|----------|---------|-------------|
| `BOT_TOKEN` | bot, backend | Telegram bot token |
| `WEBAPP_URL` | bot, CORS | HTTPS Mini App URL (Vercel) |
| `DATABASE_URL` | backend | e.g. `sqlite:///./trivia.db` |
| `VITE_API_URL` | frontend | REST API base URL |
| `VITE_WS_URL` | frontend | WebSocket base URL |
| `TELEGRAM_BOT_USERNAME` | optional | Bot username |
| `ENV` | backend | `development` or `production` |
| `CORS_ORIGINS` | backend | Extra origins (comma-separated) |
| `INIT_DATA_MAX_AGE_SECONDS` | backend | initData max age (default 86400) |

## Install dependencies

### Python

```bash
pip install -r backend/requirements.txt
pip install -r bot/requirements.txt
```

### Node (frontend)

```bash
cd frontend && npm install
```

## Local development

1. Set `.env` with `BOT_TOKEN`, `WEBAPP_URL` (use ngrok or Telegram test URL for Mini App).

2. **Backend** (from repo root):

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

Health: `GET http://localhost:8000/health`

3. **Frontend**:

```bash
cd frontend && npm run dev
```

4. **Bot**:

```bash
python -m bot.main
```

5. **Seed database** (optional):

```bash
python -m backend.db.seed
```

## Mashup image generator

Requires Pillow. Place celebrity photos in `assets/celebrities/`, then:

```bash
python games/mashup/generator.py assets/celebrities/teddy-afro.jpg assets/celebrities/aster-aweqe.jpg assets/mashups/teddy-aster.jpg
```

Output is a 400×400 split-face image.

## Celebrity images

Add JPEGs under `assets/celebrities/` using lowercase hyphenated names (e.g. `teddy-afro.jpg`). Paths in `data/celebrities.json` must match.

## Adding a new game

1. Copy `games/_template/` to `games/yourgame/`
2. Implement `index.jsx`, `engine.py`, `questions.json`
3. Add one entry to `games/registry.js` only

## Deploy

- **Frontend**: Vercel — set `VITE_API_URL`, `VITE_WS_URL` to Render backend
- **Backend**: Render — set `BOT_TOKEN`, `WEBAPP_URL`, `DATABASE_URL` on persistent disk if needed
- **Bot**: Run `bot/main.py` on a worker or same host as backend

## Phase 1 scope

Scaffold with health check, initData auth, WebSocket placeholder, game registry, sample data, and i18n shell. Full multiplayer and per-game scoring engines are incremental follow-ups.
