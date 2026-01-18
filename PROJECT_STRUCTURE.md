# Project Structure - ChatBot Médico

Estructura completa del proyecto con descripción de cada archivo.

```
proyecto-final/
│
├── README.md                       ⭐ Overview del proyecto
├── QUICKSTART.md                   ⭐ Guía de inicio rápido (EMPIEZA AQUÍ)
├── STATUS.md                       📊 Estado actual del proyecto
├── PROJECT_STRUCTURE.md            📁 Este archivo
├── .gitignore                      🔒 Archivos a ignorar en Git
│
├── backend/                        🔵 Backend FastAPI + LangGraph
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                 🚀 Punto de entrada de la aplicación
│   │   │
│   │   ├── api/                    📡 Capa de API (Endpoints REST)
│   │   │   ├── __init__.py
│   │   │   ├── models.py           📋 Modelos Pydantic (Request/Response)
│   │   │   └── routes/             🛣️ Endpoints organizados por dominio
│   │   │       ├── __init__.py
│   │   │       ├── chat.py         💬 POST /chat - Endpoint principal
│   │   │       ├── pharmacies.py   🏥 GET /pharmacies - Búsqueda farmacias
│   │   │       ├── medicines.py    💊 GET /medicines/search - Búsqueda medicamentos
│   │   │       └── health.py       ❤️ GET /health - Health check
│   │   │
│   │   ├── services/               🔧 Lógica de negocio
│   │   │   ├── __init__.py
│   │   │   ├── agent_service.py    🤖 Wrapper del LangGraph agent
│   │   │   │                          ⏳ TODO: Integrar con agent real (Persona 1)
│   │   │   ├── minsal_client.py    🇨🇱 Cliente API MINSAL (con mocks)
│   │   │   │                          ✅ Funcional, mejorar con Persona 2
│   │   │   ├── rag_service.py      🔍 Servicio RAG (con mocks)
│   │   │   │                          ⏳ TODO: Conectar Qdrant (Persona 2)
│   │   │   └── tools.py            🛠️ LangChain Tools
│   │   │                              ⏳ TODO: Crear (Persona 2)
│   │   │
│   │   ├── core/                   ⚙️ Configuración central
│   │   │   ├── __init__.py
│   │   │   ├── config.py           🔐 Settings con pydantic-settings
│   │   │   └── dependencies.py     💉 Dependency injection
│   │   │
│   │   └── utils/                  🔨 Utilidades
│   │       ├── __init__.py
│   │       └── checkpointer.py     💾 PostgreSQL checkpointer para LangGraph
│   │                                  ⏳ TODO: Completar integración
│   │
│   ├── tests/                      🧪 Tests
│   │   ├── __init__.py
│   │   ├── test_api.py             ✅ Tests de endpoints
│   │   └── test_services.py        ⏳ TODO: Tests de servicios
│   │
│   ├── requirements.txt            📦 Dependencias Python
│   ├── Dockerfile                  🐳 Container definition
│   ├── .env                        🔐 Variables de entorno (NO commitear)
│   └── .env.example                📄 Template de variables de entorno
│
├── frontend/                       🟢 Frontend Next.js
│   ├── app/                        📱 Next.js App Router
│   │   ├── page.tsx                🏠 Página principal (chat interface)
│   │   ├── layout.tsx              📐 Layout global de la app
│   │   └── globals.css             🎨 Estilos globales (Tailwind)
│   │
│   ├── components/                 🧩 Componentes React
│   │   ├── ChatInterface.tsx       💬 Componente principal del chat
│   │   │                              - Input de mensajes
│   │   │                              - Display de historial
│   │   │                              - Estado de carga
│   │   └── MessageBubble.tsx       💭 Burbuja individual de mensaje
│   │                                  - Estilo usuario/bot
│   │                                  - Display de fuentes
│   │
│   ├── lib/                        📚 Utilidades y helpers
│   │   └── api.ts                  🔌 Cliente API (TypeScript)
│   │                                  - Funciones tipo-seguras
│   │                                  - Manejo de errores
│   │
│   ├── public/                     🖼️ Assets estáticos
│   │
│   ├── package.json                📦 Dependencias Node.js
│   ├── tsconfig.json               📘 Configuración TypeScript
│   ├── next.config.js              ⚙️ Configuración Next.js
│   ├── tailwind.config.js          🎨 Configuración Tailwind CSS
│   ├── postcss.config.js           🔧 PostCSS config
│   ├── .env.local                  🔐 Variables de entorno (NO commitear)
│   ├── .env.local.example          📄 Template de variables
│   ├── vercel.json                 ☁️ Config de deployment Vercel
│   └── README.md                   📖 Documentación del frontend
│
├── deployment/                     🚀 Configuración de deployment
│   ├── docker-compose.yml          🐳 Stack completo para desarrollo local
│   │                                  - Backend FastAPI
│   │                                  - PostgreSQL
│   ├── fly.toml                    ✈️ Config para Fly.io (backend)
│   └── postgres-setup.sql          🗄️ Script de inicialización DB
│
├── docs/                           📚 Documentación del proyecto
│   ├── API.md                      📡 Documentación de endpoints
│   │                                  - Request/Response examples
│   │                                  - Códigos de error
│   │                                  - Rate limiting
│   │
│   ├── DEPLOYMENT.md               🚀 Guía de deployment
│   │                                  - Deploy a Fly.io (backend)
│   │                                  - Deploy a Vercel (frontend)
│   │                                  - Setup PostgreSQL
│   │                                  - Configuración de secrets
│   │
│   ├── TODO.md                     ✅ Lista de tareas pendientes
│   │                                  - Organizadas por prioridad
│   │                                  - Asignadas por persona
│   │                                  - Checklist de entrega
│   │
│   └── INTEGRATION.md              🔗 Guía de integración
│                                      - Interfaces entre componentes
│                                      - Timeline de integración
│                                      - Testing conjunto
│
└── .git/                           🌳 Repositorio Git (ignorar)

```

## 📊 Leyenda

- ⭐ Archivo importante para empezar
- 🔵 Backend (Python/FastAPI)
- 🟢 Frontend (TypeScript/Next.js)
- 📡 API Layer
- 🔧 Business Logic
- 🧩 UI Components
- 🚀 Deployment
- 📚 Documentation
- ✅ Completado
- ⏳ Pendiente/En progreso
- 🔐 Sensible (no commitear)

## 🎯 Archivos Clave por Rol

### Tu Responsabilidad (API + Frontend + Deploy)

**Ya completados:**
- ✅ `backend/app/main.py` - FastAPI app
- ✅ `backend/app/api/routes/*.py` - Todos los endpoints
- ✅ `backend/app/services/agent_service.py` - Con mock
- ✅ `frontend/components/ChatInterface.tsx` - UI principal
- ✅ `frontend/lib/api.ts` - Cliente API
- ✅ `deployment/docker-compose.yml` - Stack local
- ✅ `deployment/fly.toml` - Config Fly.io
- ✅ Toda la documentación

**Pendientes:**
- ⏳ `backend/app/utils/checkpointer.py` - Completar integración
- ⏳ Testing end-to-end
- ⏳ Deploy a producción

### Persona 1 (LangGraph)

**Debe crear:**
- ⏳ `backend/app/services/langgraph_agent.py` - Agent principal
  - Función `build_agent()` que retorna grafo compilado
  - Definición de estado
  - Nodos y edges
  - Integración con checkpointer

**Debe modificar:**
- ⏳ `backend/app/services/agent_service.py` - Usar agent real en vez de mock

### Persona 2 (RAG + Tools)

**Debe completar:**
- ⏳ `backend/app/services/rag_service.py` - Conectar Qdrant
- ⏳ `backend/app/services/minsal_client.py` - Optimizar si es necesario

**Debe crear:**
- ⏳ `backend/app/services/tools.py` - LangChain Tools
  - `buscar_medicamento`
  - `buscar_farmacias_turno`

## 📝 Archivos de Configuración

### Variables de Entorno

**Backend** (`.env`):
```env
OPENAI_API_KEY=sk-...
POSTGRES_PASSWORD=...
QDRANT_URL=https://...
QDRANT_API_KEY=...
```

**Frontend** (`.env.local`):
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### Deployment

**Fly.io** (`deployment/fly.toml`):
- App name
- Region
- Build config
- Resources (CPU/RAM)
- Health checks

**Vercel** (`frontend/vercel.json`):
- Framework detection
- Build command
- Output directory
- Regions

## 🔍 Cómo Navegar el Proyecto

### 1. Primera vez en el proyecto
→ Leer `QUICKSTART.md`

### 2. Entender la arquitectura
→ Leer `README.md`

### 3. Ver qué falta hacer
→ Leer `docs/TODO.md`

### 4. Preparar integración
→ Leer `docs/INTEGRATION.md`

### 5. Deployar
→ Leer `docs/DEPLOYMENT.md`

### 6. Usar la API
→ Leer `docs/API.md` o visitar `/docs`

## 📦 Dependencias Principales

### Backend
- `fastapi` - Web framework
- `uvicorn` - ASGI server
- `langchain` - LLM framework
- `langgraph` - Graph-based agents
- `langserve` - Serve LangChain apps
- `psycopg2-binary` - PostgreSQL client
- `qdrant-client` - Vector store client
- `pydantic` - Data validation

### Frontend
- `next` - React framework
- `react` - UI library
- `typescript` - Type safety
- `tailwindcss` - CSS framework
- `axios` - HTTP client
- `date-fns` - Date utilities

## 🎓 Concepts Utilizados

- **FastAPI**: Modern Python web framework
- **LangGraph**: Stateful agent orchestration
- **LangServe**: Deploy LangChain apps as APIs
- **RAG**: Retrieval-Augmented Generation
- **Vector Store**: Qdrant for semantic search
- **Checkpointing**: Persist conversation state
- **CORS**: Cross-Origin Resource Sharing
- **Docker**: Containerization
- **Next.js App Router**: File-based routing
- **Tailwind CSS**: Utility-first CSS

## 🔗 Enlaces Útiles

- **FastAPI**: https://fastapi.tiangolo.com
- **LangGraph**: https://langchain-ai.github.io/langgraph/
- **Next.js**: https://nextjs.org
- **Fly.io**: https://fly.io/docs
- **Vercel**: https://vercel.com/docs
- **Qdrant**: https://qdrant.tech/documentation/

## 📞 Próximos Pasos

1. **Setup local**: `QUICKSTART.md`
2. **Ver tareas**: `docs/TODO.md`
3. **Coordinar equipo**: `docs/INTEGRATION.md`
4. **Deployar**: `docs/DEPLOYMENT.md`

¡Todo listo para empezar! 🚀
