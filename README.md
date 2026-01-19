# ChatBot Médico - Proyecto Final Diplomado IA

Sistema de chatbot médico para consultas sobre farmacias de turno y medicamentos en Chile.

## 🌳 Workflow GitFlow

**Ramas principales:**
- `main` - Código en producción (protegida)
- `develop` - Desarrollo e integración (protegida) ← **Base para features**

**Para contribuir:**
1. Lee `EMPEZAR_AQUI.md` primero
2. Lee `docs/GITFLOW_GUIDE.md` para workflow completo
3. Lee `GITFLOW_QUICKSTART.md` para comandos rápidos

**Quick Start:**
```bash
git checkout develop && git pull origin develop && git checkout -b feature/tu-feature
# ... hacer cambios ...
git add . && git commit -m "feat: descripción"
git push -u origin feature/tu-feature
gh pr create --base develop
```

## 🎯 Descripción del Proyecto

Este proyecto implementa un chatbot conversacional que:

- ✅ Consulta farmacias de turno usando la API del MINSAL
- ✅ Proporciona información sobre medicamentos desde un vademécum (RAG)
- ✅ Mantiene conversaciones con historial por usuario
- ✅ Tiene guardrails para NO dar recomendaciones médicas

## 🏗️ Arquitectura

```
┌─────────────────┐
│  Frontend       │
│  (Next.js)      │  → Deploy en Vercel
│  Vercel         │
└────────┬────────┘
         │ HTTP/REST
         ▼
┌─────────────────┐
│  Backend API    │
│  (FastAPI)      │  → Deploy en Fly.io
│  + LangServe    │
└────────┬────────┘
         │
    ┌────┴────────────────────┐
    │                         │
    ▼                         ▼
┌──────────┐          ┌─────────────┐
│LangGraph │          │  Services   │
│  Agent   │          │  - MINSAL   │
│          │          │  - RAG      │
│PostgreSQL│          │  - Qdrant   │
│Checkpoint│          └─────────────┘
└──────────┘
```

## 📁 Estructura del Proyecto

```
proyecto-final/
├── backend/              # FastAPI + LangGraph
│   ├── app/
│   │   ├── api/         # Endpoints REST
│   │   ├── services/    # Lógica de negocio
│   │   ├── core/        # Configuración
│   │   └── main.py      # App principal
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .env
│
├── frontend/            # Next.js
│   ├── app/            # Pages (App Router)
│   ├── components/     # Componentes React
│   ├── lib/           # API client
│   └── package.json
│
├── deployment/         # Configs de deployment
│   ├── docker-compose.yml
│   ├── fly.toml
│   └── postgres-setup.sql
│
└── docs/              # Documentación
    ├── API.md
    ├── DEPLOYMENT.md
    └── TODO.md
```

## 🚀 Quick Start

### Backend (FastAPI)

```bash
cd backend

# Crear ambiente virtual
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Instalar dependencias
pip install -r requirements.txt

# Configurar .env (copiar de .env.example)
cp .env.example .env
# Editar .env con tus API keys

# Ejecutar servidor
uvicorn app.main:app --reload

# API disponible en: http://localhost:8000
# Docs: http://localhost:8000/docs
```

### Frontend (Next.js)

```bash
cd frontend

# Instalar dependencias
npm install

# Configurar .env.local
cp .env.local.example .env.local
# Editar con la URL de tu backend

# Ejecutar en desarrollo
npm run dev

# Frontend disponible en: http://localhost:3000
```

### Con Docker Compose (Full Stack)

```bash
cd deployment

# Configurar variables de entorno
export OPENAI_API_KEY=your_key_here
export QDRANT_URL=your_qdrant_url
export QDRANT_API_KEY=your_qdrant_key

# Levantar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f
```

## 🔧 Estado Actual

### ✅ Implementado

- [x] Estructura completa del proyecto
- [x] Backend FastAPI con todos los endpoints
- [x] Service layer con mocks (MINSAL, RAG, Agent)
- [x] Frontend Next.js con interfaz de chat
- [x] Cliente API en TypeScript
- [x] Configuración Docker
- [x] Configs de deployment (Fly.io + Vercel)
- [x] Documentación base

### 🚧 Pendiente (ver TODO.md)

- [ ] Integración con LangGraph agent real
- [ ] Setup PostgreSQL checkpointer
- [ ] Integración con RAG/Qdrant (Persona 2)
- [ ] Testing del sistema completo
- [ ] Deploy a producción

## 👥 Equipo y Responsabilidades

- **Persona 1**: LangGraph agent (orquestación conversacional)
- **Persona 2**: RAG + API MINSAL tools
- **Persona 3**: API + Frontend + Deployment

## 📚 Documentación

- [API Documentation](./docs/API.md) - Endpoints y ejemplos
- [Deployment Guide](./docs/DEPLOYMENT.md) - Guía de deployment
- [TODO List](./docs/TODO.md) - Tareas pendientes

## 🔑 Variables de Entorno Requeridas

### Backend

```env
OPENAI_API_KEY=sk-...
POSTGRES_PASSWORD=...
QDRANT_URL=https://...  (opcional, usando mocks)
QDRANT_API_KEY=...      (opcional, usando mocks)
```

### Frontend

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

## 🧪 Testing

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## 📦 Deployment

### Backend → Fly.io

```bash
cd deployment
fly launch
fly deploy
```

### Frontend → Vercel

```bash
cd frontend
vercel deploy
```

Ver [DEPLOYMENT.md](./docs/DEPLOYMENT.md) para instrucciones detalladas.

## ⚠️ Importante

Este sistema es para fines educativos y no reemplaza la consulta médica profesional.
El chatbot incluye guardrails para rechazar recomendaciones médicas.

## 📄 Licencia

Proyecto académico - Diplomado en IA
