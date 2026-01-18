# TODO List - ChatBot Médico

Tareas pendientes organizadas por prioridad y responsable.

## 🔴 Crítico - Necesario para funcionamiento básico

### Tu Responsabilidad (API + Frontend + Deploy)

- [ ] **Setup PostgreSQL checkpointer para LangGraph**
  - [ ] Crear tabla de checkpoints en PostgreSQL
  - [ ] Implementar `app/utils/checkpointer.py` con configuración de PostgreSQL
  - [ ] Integrar checkpointer en `agent_service.py`
  - [ ] Testing de persistencia de conversaciones
  - **Archivos**: `backend/app/utils/checkpointer.py`
  - **Docs**: https://langchain-ai.github.io/langgraph/reference/checkpoints/

- [ ] **Instalar dependencias del frontend**
  ```bash
  cd frontend
  npm install
  ```

- [ ] **Testing del sistema completo**
  - [ ] Probar backend con `pytest`
  - [ ] Probar flujo de chat end-to-end
  - [ ] Verificar manejo de errores
  - [ ] Testing de CORS entre frontend y backend

- [ ] **Deploy inicial a producción**
  - [ ] Deploy backend a Fly.io (seguir DEPLOYMENT.md)
  - [ ] Deploy frontend a Vercel
  - [ ] Configurar variables de entorno en ambos
  - [ ] Verificar conexión entre frontend y backend

### Persona 1 (LangGraph Agent)

- [ ] **Implementar LangGraph Agent Real**
  - [ ] Crear archivo `backend/app/services/langgraph_agent.py`
  - [ ] Definir estado del grafo (State)
  - [ ] Implementar nodos del grafo:
    - [ ] Nodo de clasificación de intención
    - [ ] Nodo de llamada a herramienta MINSAL
    - [ ] Nodo de llamada a RAG
    - [ ] Nodo de respuesta
    - [ ] Nodo de guardrail (rechazo de recomendaciones)
  - [ ] Configurar edges y routing
  - [ ] Integrar checkpointer de PostgreSQL
  - [ ] Función `build_agent()` que retorna el grafo compilado
  - **Archivos**: `backend/app/services/langgraph_agent.py`

- [ ] **Reemplazar mock en agent_service.py**
  ```python
  from app.services.langgraph_agent import build_agent

  class AgentService:
      def __init__(self):
          self.agent = build_agent()
          self.mock_mode = False
  ```

- [ ] **Testing del agent**
  - [ ] Unit tests para cada nodo
  - [ ] Integration tests del flujo completo
  - [ ] Testing de checkpointing

### Persona 2 (RAG + MINSAL Tools)

- [ ] **Implementar RAG Service Real**
  - [ ] Setup Qdrant Cloud y obtener credentials
  - [ ] Procesar dataset del vademécum (Kaggle)
  - [ ] Crear embeddings con OpenAI
  - [ ] Subir embeddings a Qdrant
  - [ ] Implementar búsqueda semántica en `rag_service.py`
  - [ ] Remover `mock_mode` y usar Qdrant real
  - **Dataset**: https://www.kaggle.com/datasets/anoopjohny/comprehensive-drug-information-dataset
  - **Archivos**: `backend/app/services/rag_service.py`

- [ ] **Verificar MINSAL Client**
  - [ ] Testing de `minsal_client.py` con API real
  - [ ] Manejar errores de la API (timeout, rate limit)
  - [ ] Agregar caché si es necesario
  - **Archivos**: `backend/app/services/minsal_client.py`

- [ ] **Crear LangChain Tools**
  - [ ] Tool para búsqueda en vademécum
  - [ ] Tool para búsqueda de farmacias
  - [ ] Tool para farmacias de turno
  - **Archivos**: `backend/app/services/tools.py` (crear)

## 🟡 Importante - Mejoras de calidad

### Tu Responsabilidad

- [ ] **LangServe Integration**
  - [ ] Descomentar código de LangServe en `main.py`
  - [ ] Exponer agent como endpoint `/agent`
  - [ ] Testing de streaming con LangServe
  - **Archivos**: `backend/app/main.py:85-95`

- [ ] **Mejorar UI del Frontend**
  - [ ] Agregar indicador de "escribiendo..."
  - [ ] Mostrar farmacias en mapa (Google Maps API)
  - [ ] Componente para mostrar info de medicamentos (cards)
  - [ ] Dark mode
  - [ ] Responsive en móviles
  - **Archivos**: `frontend/components/`

- [ ] **Testing Automatizado**
  - [ ] Configurar pytest para backend
  - [ ] Tests de endpoints (`backend/tests/test_api.py`)
  - [ ] Tests de servicios (`backend/tests/test_services.py`)
  - [ ] Jest/React Testing Library para frontend

- [ ] **Error Handling & Logging**
  - [ ] Logging estructurado (JSON logs)
  - [ ] Sentry o similar para error tracking
  - [ ] Retry logic en llamadas a APIs externas

- [ ] **Monitoring & Observability**
  - [ ] Healthcheck avanzado (verificar DB, OpenAI, Qdrant)
  - [ ] Métricas con Prometheus o similar
  - [ ] Dashboards en Fly.io/Vercel

### Equipo Completo

- [ ] **Documentación del Proyecto Final**
  - [ ] Informe: Caso de negocio y justificación
  - [ ] Informe: Decisiones de diseño
  - [ ] Informe: Seguridad, privacidad, calidad
  - [ ] Matriz de riesgos
  - [ ] Demo video del sistema funcionando

- [ ] **Testing de Integración End-to-End**
  - [ ] Flujo: Usuario pregunta por farmacias → Agent llama MINSAL tool → Respuesta
  - [ ] Flujo: Usuario pregunta por medicamento → Agent llama RAG tool → Respuesta
  - [ ] Flujo: Usuario pide recomendación → Guardrail rechaza → Mensaje apropiado
  - [ ] Flujo: Conversación multi-turn con historial

## 🟢 Nice to Have - Features adicionales

- [ ] **Authentication & Authorization**
  - [ ] JWT o API keys para acceso
  - [ ] Rate limiting por usuario
  - [ ] Dashboard de admin

- [ ] **Analytics**
  - [ ] Tracking de queries más comunes
  - [ ] Métricas de satisfacción del usuario
  - [ ] A/B testing de respuestas

- [ ] **Features Adicionales**
  - [ ] Export de conversación a PDF
  - [ ] Compartir conversación (link público)
  - [ ] Notificaciones de farmacias cercanas
  - [ ] Integración con WhatsApp

- [ ] **Optimizaciones**
  - [ ] Caché de respuestas frecuentes (Redis)
  - [ ] CDN para assets del frontend
  - [ ] Optimización de bundle size

## 📋 Checklist Pre-Entrega

### Funcionalidad
- [ ] ✅ API recibe user_id y pregunta
- [ ] ✅ Mantiene historial de conversación
- [ ] ✅ Interfaz conversacional funcional
- [ ] ✅ Deployment en cloud
- [ ] ⏳ RAG semántico funcionando (Persona 2)
- [ ] ⏳ LangGraph agent funcionando (Persona 1)
- [ ] ⏳ Datos externos (MINSAL API) integrados (Persona 2)
- [ ] ⏳ Manejo de historial con checkpointer (tú + Persona 1)

### Documentación
- [ ] ✅ README con instrucciones
- [ ] ✅ API documentation
- [ ] ✅ Deployment guide
- [ ] ⏳ Informe de seguridad, privacidad, calidad
- [ ] ⏳ Matriz de riesgos

### Deployment
- [ ] ⏳ Backend en Fly.io funcionando
- [ ] ⏳ Frontend en Vercel funcionando
- [ ] ⏳ PostgreSQL configurado
- [ ] ⏳ Variables de entorno configuradas

## 🎯 Próximos Pasos Inmediatos

**Esta semana:**

1. **TÚ**:
   ```bash
   # 1. Instalar dependencias del frontend
   cd frontend && npm install

   # 2. Probar el stack localmente
   cd ../deployment && docker-compose up

   # 3. Implementar PostgreSQL checkpointer
   # Ver: backend/app/utils/checkpointer.py
   ```

2. **Coordinar con Persona 1**:
   - Definir interface del LangGraph agent
   - Función `build_agent()` que retorna el grafo
   - Testing del agent con tus endpoints

3. **Coordinar con Persona 2**:
   - Status del RAG (¿Qdrant listo?)
   - Tools de LangChain disponibles
   - Testing de MINSAL API

4. **Todos juntos**:
   - Meeting de integración
   - Testing end-to-end
   - Preparar deploy a producción

## 📞 Notas de Integración

### Para Persona 1 (LangGraph)

Cuando tengas el agent listo, la integración es simple:

```python
# Tu archivo: backend/app/services/langgraph_agent.py
from langgraph.graph import StateGraph
from langgraph.checkpoint.postgres import PostgresSaver

def build_agent():
    # Tu implementación aquí
    graph = StateGraph(...)
    # ... definir nodos y edges
    return graph.compile(checkpointer=get_checkpointer())

# En agent_service.py, yo cambiaré:
self.agent = build_agent()  # En lugar del mock
```

### Para Persona 2 (RAG + Tools)

Necesito de ti:

```python
# Implementación real de:
async def search_medicines(query: str, limit: int) -> List[Dict]:
    # Conectar a Qdrant
    # Buscar con embeddings
    # Retornar resultados
    pass

# Y también:
from langchain.tools import tool

@tool
def buscar_medicamento(nombre: str) -> str:
    """Busca información sobre un medicamento"""
    # Tu implementación
    pass
```

## ✅ Leyenda

- ✅ = Completado
- ⏳ = En progreso / Pendiente
- 🔴 = Crítico
- 🟡 = Importante
- 🟢 = Nice to have
