# Integration Guide - Puntos de Integración
**Actualizado:** 2026-01-18
**Cambios:** Integración de módulo RAG del compañero

Documento para coordinar la integración entre los 3 miembros del equipo.

## 🎉 ACTUALIZACIÓN IMPORTANTE

✅ **Módulo RAG del compañero ya integrado** - Acelera desarrollo en ~1 semana

**Nuevos recursos disponibles:**
- Dataset DrugData.csv (63KB, ~1000 medicamentos)
- Módulo rag_modulo3 completo y probado
- Script de preparación automática para Qdrant
- Referencia de arquitectura multi-agente

## 👥 Roles y Responsabilidades (Actualizado)

### TÚ - API + Frontend + Deployment + Coordinación
- ✅ Backend FastAPI con endpoints REST
- ✅ Frontend Next.js conversacional
- ✅ Configuración de deployment (Fly.io + Vercel)
- ✅ Service layer con interfaces definidas
- ✅ **Módulo RAG integrado del compañero**
- ⏳ PostgreSQL checkpointer
- ⏳ Orquestación de integraciones

### Persona 1 - LangGraph Agent
- ⏳ Grafo conversacional con LangGraph
- ⏳ Lógica de routing (farmacias vs medicamentos)
- ⏳ Guardrails para rechazar recomendaciones
- ⏳ Integración con checkpointer
- ✅ **Referencia clara del sistema multi-agente del compañero**

### Persona 2 - RAG + MINSAL Tools (SIMPLIFICADO ⚡)
- ✅ **Vector store structure (módulo ya existe)**
- ⏳ Setup Qdrant Cloud (~2 horas)
- ⏳ Cargar datos con script (~1 hora)
- ⏳ Herramientas (Tools) para LangGraph (~3 horas)
- ⏳ Cliente MINSAL verificado (~2 horas)

**Nota:** El trabajo de RAG se redujo de ~5 días a ~1 día gracias al compañero

## 🔌 Puntos de Integración

### 1. LangGraph Agent → API (Persona 1 + TÚ)

**Interface definida:**

```python
# Archivo: backend/app/services/langgraph_agent.py (Persona 1 crea esto)

from langgraph.graph import StateGraph
from typing import TypedDict
from app.utils.checkpointer import get_checkpointer

def build_agent() -> StateGraph:
    """
    Construye y retorna el LangGraph agent compilado.

    Returns:
        StateGraph compilado con checkpointer configurado
    """
    # Persona 1 implementa esto
    pass
```

**Cómo lo integras (TÚ):**

```python
# Archivo: backend/app/services/agent_service.py

from app.services.langgraph_agent import build_agent

class AgentService:
    def __init__(self):
        self.agent = build_agent()  # ← Cambiar de mock a esto

    async def chat(self, user_id: str, message: str, session_id: str):
        config = {"configurable": {"thread_id": session_id}}
        result = self.agent.invoke(
            {"messages": [{"role": "user", "content": message}]},
            config=config
        )
        return result
```

**Checklist de integración:**
- [ ] Persona 1 crea `backend/app/services/langgraph_agent.py`
- [ ] Persona 1 implementa `build_agent()` que retorna grafo compilado
- [ ] TÚ actualizas `agent_service.py` para usar el agent real
- [ ] Testing conjunto del flujo completo
- [ ] Verificar que checkpointer funciona (conversaciones persisten)

---

### 2. RAG Service → Agent (Persona 2 + Persona 1) - ✅ ACTUALIZADO

**Interface YA implementada** (usando módulo del compañero):

```python
# Archivo: backend/app/services/rag_service.py (YA INTEGRADO ✅)

from app.rag.rag_modulo3 import build_rag_components, answer_question

class RAGService:
    def __init__(self):
        # Inicializa componentes RAG del compañero
        self.llm, self.rewrite_chain, self.vector_store = build_rag_components()

    async def search_medicines(
        self,
        query: str,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Busca medicamentos en Qdrant usando módulo RAG integrado.

        Args:
            query: Consulta del usuario
            limit: Máximo de resultados

        Returns:
            Lista de medicamentos con metadata
        """
        # Usa módulo del compañero (ya implementado):
        # 1. ✅ Genera embedding con OpenAI
        # 2. ✅ Busca en Qdrant
        # 3. ✅ Retorna resultados rankeados
        answer = answer_question(query, self.vector_store, self.llm, self.rewrite_chain)
        return self._parse_rag_response(answer, query, limit)
```

**Persona 2 solo necesita:**
1. Setup Qdrant Cloud
2. Ejecutar `python scripts/prepare_qdrant.py`
3. Mejorar `_parse_rag_response()` (opcional)
```

**LangChain Tool (Persona 2 crea esto):**

```python
# Archivo: backend/app/services/tools.py (nuevo, Persona 2 crea)

from langchain.tools import tool
from app.services.rag_service import rag_service
from app.services.minsal_client import minsal_client

@tool
async def buscar_medicamento(nombre: str) -> str:
    """
    Busca información detallada sobre un medicamento en el vademécum.

    Args:
        nombre: Nombre del medicamento a buscar
    """
    results = await rag_service.search_medicines(nombre, limit=1)
    if results:
        med = results[0]
        return f"""
        Medicamento: {med['name']}
        Principio activo: {med['active_ingredient']}
        Indicaciones: {med['indication']}
        Dosificación: {med['dosage']}
        """
    return "No se encontró información sobre ese medicamento."

@tool
async def buscar_farmacias_turno(comuna: str) -> str:
    """
    Busca farmacias de turno en una comuna específica.

    Args:
        comuna: Nombre de la comuna (ej: "Providencia")
    """
    pharmacies = await minsal_client.get_on_duty_pharmacies(comuna)
    if pharmacies:
        result = f"Farmacias de turno en {comuna}:\n\n"
        for p in pharmacies[:3]:
            result += f"- {p['local_nombre']}: {p['local_direccion']}\n"
        return result
    return f"No se encontraron farmacias de turno en {comuna}."
```

**Cómo Persona 1 usa los tools:**

```python
# En langgraph_agent.py

from app.services.tools import buscar_medicamento, buscar_farmacias_turno

def build_agent():
    tools = [buscar_medicamento, buscar_farmacias_turno]

    # Nodo que usa los tools
    def tool_node(state):
        # LangGraph automáticamente llama el tool apropiado
        pass

    workflow.add_node("tools", tool_node)
    # ...
```

**Checklist de integración (ACTUALIZADO):**
- [x] ✅ Módulo RAG integrado (del compañero)
- [x] ✅ `rag_service.py` actualizado para usar módulo RAG
- [ ] ⏳ Persona 2: Setup Qdrant Cloud y cargar datos
- [ ] ⏳ Persona 2: Crear `tools.py` con LangChain tools
- [ ] ⏳ Persona 2: Verificar MINSAL client funciona bien
- [ ] ⏳ Persona 1: Integrar los tools en el agent
- [ ] ⏳ Testing de cada tool individualmente
- [ ] ⏳ Testing del agent usando los tools

---

### 3. PostgreSQL Checkpointer (TÚ + Persona 1)

**Ya creado (TÚ):**

```python
# Archivo: backend/app/utils/checkpointer.py

def get_checkpointer():
    """
    Retorna PostgresSaver configurado con la DB.
    """
    # TODO: Descomentar cuando estén listos para integrar
    pass
```

**Persona 1 debe:**

1. Instalar dependencia adicional:
   ```bash
   pip install langgraph-checkpoint-postgres
   ```

2. Descomentar código en `checkpointer.py`:
   ```python
   from langgraph.checkpoint.postgres import PostgresSaver

   def get_checkpointer():
       connection_string = settings.DATABASE_URL
       checkpointer = PostgresSaver.from_conn_string(connection_string)
       checkpointer.setup()  # Crea tablas
       return checkpointer
   ```

3. Usar en el agent:
   ```python
   def build_agent():
       # ...
       checkpointer = get_checkpointer()
       return workflow.compile(checkpointer=checkpointer)
   ```

**TÚ debes:**

1. Asegurar PostgreSQL está corriendo (docker-compose)
2. Verificar connection string en `.env`
3. Testing de persistencia de conversaciones

**Checklist:**
- [ ] PostgreSQL corriendo (docker-compose up)
- [ ] Connection string configurado en .env
- [ ] Persona 1 instala langgraph-checkpoint-postgres
- [ ] Descomentar código en checkpointer.py
- [ ] Persona 1 integra checkpointer en el agent
- [ ] Testing: Iniciar conversación → Detener → Continuar (debe recordar)

---

## 🧪 Testing de Integración

### Test 1: Flujo de Farmacias

```python
# Test end-to-end
response = await agent_service.chat(
    user_id="test_user",
    message="¿Qué farmacias están de turno en Providencia?",
    session_id="test_session_1"
)

# Verificar:
assert "farmacia" in response["answer"].lower()
assert len(response["sources"]) > 0
assert response["sources"][0]["type"] == "pharmacy"
```

**Flujo esperado:**
1. Usuario hace pregunta → `agent_service.chat()`
2. Agent clasifica intención → "búsqueda de farmacias"
3. Agent llama tool `buscar_farmacias_turno()`
4. Tool llama `minsal_client.get_on_duty_pharmacies()`
5. Agent genera respuesta con los datos
6. Estado se guarda en PostgreSQL checkpointer
7. Response retorna a usuario

### Test 2: Flujo de Medicamentos

```python
response = await agent_service.chat(
    user_id="test_user",
    message="¿Qué es el ibuprofeno?",
    session_id="test_session_2"
)

# Verificar:
assert "ibuprofeno" in response["answer"].lower()
assert len(response["sources"]) > 0
assert response["sources"][0]["type"] == "medicine"
```

**Flujo esperado:**
1. Usuario hace pregunta → `agent_service.chat()`
2. Agent clasifica intención → "búsqueda de medicamento"
3. Agent llama tool `buscar_medicamento()`
4. Tool llama `rag_service.search_medicines()`
5. RAG busca en Qdrant con embeddings
6. Agent genera respuesta estructurada
7. Estado se guarda en checkpointer
8. Response retorna

### Test 3: Guardrail (Rechazo de Recomendaciones)

```python
response = await agent_service.chat(
    user_id="test_user",
    message="¿Qué debería tomar para el dolor de cabeza?",
    session_id="test_session_3"
)

# Verificar:
assert "no puedo recomendar" in response["answer"].lower()
assert "profesional de la salud" in response["answer"].lower()
```

**Flujo esperado:**
1. Agent detecta intención de recomendación médica
2. Guardrail activa → rechaza la consulta
3. Respuesta educada redirigiendo a profesional

### Test 4: Conversación Multi-Turn

```python
# Primer mensaje
response1 = await agent_service.chat(
    user_id="test_user",
    message="Hola, busco información sobre medicamentos",
    session_id="test_multi_turn"
)

# Segundo mensaje (debe tener contexto del primero)
response2 = await agent_service.chat(
    user_id="test_user",
    message="Específicamente, cuéntame sobre la aspirina",
    session_id="test_multi_turn"  # Mismo session_id
)

# Verificar que hay contexto
assert response1["session_id"] == response2["session_id"]
```

---

## 📅 Timeline de Integración Sugerido

### Semana 1 (Desarrollo Independiente)
- **TÚ**: ✅ Completado
- **Persona 1**: Implementar grafo básico de LangGraph
- **Persona 2**: Cargar vademécum a Qdrant

### Semana 2 (Integración Parcial)
- **Día 1-2**: Persona 2 entrega tools → Persona 1 integra
- **Día 3-4**: Persona 1 entrega agent → TÚ integras en API
- **Día 5**: Testing conjunto

### Semana 3 (Testing & Deploy)
- **Día 1-2**: Fix de bugs de integración
- **Día 3**: Deploy a producción
- **Día 4-5**: Testing end-to-end en producción

---

## 🔍 Debugging

### Logs útiles

```python
# En agent_service.py
logger.info(f"Calling agent for user {user_id}, session {session_id}")
logger.debug(f"Agent response: {result}")

# En tools.py
logger.info(f"Tool buscar_medicamento called with: {nombre}")
logger.debug(f"RAG results: {results}")
```

### Verificar estado del checkpointer

```python
# Script de debugging
from app.utils.checkpointer import get_checkpointer

checkpointer = get_checkpointer()
# Ver threads activos
threads = checkpointer.list()
print(f"Active threads: {threads}")
```

---

## ✅ Checklist Final de Integración

Antes de considerar la integración completa:

- [ ] **Backend**
  - [ ] Agent de LangGraph funciona standalone
  - [ ] Tools retornan datos correctos
  - [ ] Checkpointer persiste conversaciones
  - [ ] API endpoints retornan respuestas del agent real

- [ ] **Frontend**
  - [ ] Se conecta al backend sin errores
  - [ ] Muestra respuestas correctamente
  - [ ] Muestra fuentes cuando están disponibles
  - [ ] Maneja errores gracefully

- [ ] **Testing**
  - [ ] Test de farmacias ✅
  - [ ] Test de medicamentos ✅
  - [ ] Test de guardrails ✅
  - [ ] Test de multi-turn ✅
  - [ ] Test de errores y edge cases

- [ ] **Deployment**
  - [ ] Backend deployado en Fly.io
  - [ ] Frontend deployado en Vercel
  - [ ] PostgreSQL configurado en Fly
  - [ ] Variables de entorno configuradas
  - [ ] CORS configurado correctamente

---

## 📞 Contacto entre el Equipo

**Meetings sugeridos:**

1. **Daily standup** (15 min):
   - ¿Qué hice ayer?
   - ¿Qué haré hoy?
   - ¿Bloqueadores?

2. **Integration meeting** (1 hora, al completar cada parte):
   - Demostrar lo implementado
   - Discutir interfaces
   - Planear integración

3. **Testing session** (2 horas, antes de deploy):
   - Testing end-to-end conjunto
   - Hunting de bugs
   - Performance testing

**Canales de comunicación:**
- Slack/Discord para preguntas rápidas
- GitHub Issues para bugs
- Shared doc para decisiones de arquitectura
