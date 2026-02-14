# Gemini Chat API

A production-ready chat application powered by **Google Gemini AI**, built with FastAPI and a modern dark-themed UI. Ready for deployment on **Google Cloud Run**, **Docker**, or any container platform.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.115-green)
![Docker](https://img.shields.io/badge/Docker-Ready-blue)
![Cloud Run](https://img.shields.io/badge/Cloud%20Run-Ready-orange)

## Features

- 🤖 **Google Gemini AI** — chat with Gemini models via the official SDK
- 💬 **Modern Chat UI** — dark theme, markdown rendering, typing indicators
- 🐳 **Docker Ready** — production Dockerfile with non-root user
- ☁️ **Cloud Run Ready** — respects `PORT` env var, health-check endpoint
- ⚙️ **Configurable** — API key & model name via environment variables

## Quick Start

### 1. Clone & Install

```bash
git clone https://github.com/<YOUR_USERNAME>/gemini-api.git
cd gemini-api
pip install -r requirements.txt
```

### 2. Configure

```bash
cp .env.example .env
# Edit .env and add your Gemini API key
```

| Variable | Required | Default | Description |
|---|---|---|---|
| `GEMINI_API_KEY` | ✅ | — | Your Google Gemini API key |
| `GEMINI_MODEL` | ❌ | `gemini-2.0-flash` | Gemini model to use |

### 3. Run

```bash
python main.py
```

Open [http://localhost:8080](http://localhost:8080) in your browser.

---

## Docker

### Build & Run

```bash
docker build -t gemini-api .
docker run -p 8080:8080 -e GEMINI_API_KEY=your-key gemini-api
```

### Pull from DockerHub

```bash
docker pull <YOUR_DOCKERHUB_USERNAME>/gemini-api:latest
docker run -p 8080:8080 -e GEMINI_API_KEY=your-key <YOUR_DOCKERHUB_USERNAME>/gemini-api:latest
```

---

## Deploy to Cloud Run

```bash
# Build and push to Container Registry
gcloud builds submit --tag gcr.io/YOUR_PROJECT_ID/gemini-api

# Deploy
gcloud run deploy gemini-api \
  --image gcr.io/YOUR_PROJECT_ID/gemini-api \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars "GEMINI_API_KEY=your-key,GEMINI_MODEL=gemini-2.0-flash"
```

Or deploy the DockerHub image directly:

```bash
gcloud run deploy gemini-api \
  --image docker.io/<YOUR_DOCKERHUB_USERNAME>/gemini-api:latest \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated \
  --set-env-vars "GEMINI_API_KEY=your-key"
```

---

## API Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/` | Chat UI |
| `GET` | `/api/health` | Health check |
| `POST` | `/api/chat` | Send a message |

### POST `/api/chat`

```json
// Request
{ "message": "What is quantum computing?" }

// Response
{ "response": "Quantum computing is…" }
```

---

## License

MIT
