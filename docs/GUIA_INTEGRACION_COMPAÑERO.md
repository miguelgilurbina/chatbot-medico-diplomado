# Guía de Integración - Proyecto del Compañero

**Fecha:** 2026-01-18
**Autor:** Equipo
**Objetivo:** Integrar componentes útiles del proyecto de fsalfate1

---

## 🎯 Resumen de Cambios

Esta guía detalla cómo integrar los componentes más valiosos del proyecto del compañero:

1. ✅ **RAG completo** - Sistema funcional de búsqueda semántica
2. ✅ **Dataset DrugData.csv** - Base de datos de medicamentos
3. ✅ **Script de carga** - Preparación automática de datos para Qdrant
4. 💡 **Referencia de agentes** - Inspiración para LangGraph

---

## 📋 Pre-requisitos

### 1. Clonar Repositorio del Compañero

```bash
# En el directorio padre de tu proyecto
cd ..
git clone https://github.com/fsalfate1/proyecto_final_diplomado_compartir compañero_proyecto
cd "proyecto final"
```

### 2. Verificar Estructura Actual

```bash
ls backend/
# Deberías ver: app/, requirements.txt, Dockerfile, etc.
```

---

## 🚀 PARTE 1: Integrar Dataset y Scripts

### Paso 1.1: Copiar Dataset de Medicamentos

```bash
# Crear directorio si no existe
mkdir -p backend/data

# Copiar CSV
cp ../compañero_proyecto/excel/DrugData.csv backend/data/

# Verificar
ls -lh backend/data/DrugData.csv
```

**Contenido esperado:** CSV con columnas como:
- Nombre del medicamento
- Precio
- Presentación
- Laboratorio
- Descripción

### Paso 1.2: Copiar Módulo RAG Completo

```bash
# Copiar módulo completo
cp -r ../compañero_proyecto/src/rag_modulo3 backend/app/rag

# Estructura creada:
# backend/app/rag/
#   ├── __init__.py
#   ├── config.py           # Configuración Qdrant
#   ├── preparation.py      # Preparación de corpus
#   ├── prompts.py          # Templates de prompts
#   └── chain.py            # Chain de búsqueda
```

### Paso 1.3: Crear Script de Preparación

Crear `backend/scripts/prepare_qdrant.py`:

```python
"""Script para cargar datos de medicamentos a Qdrant."""

from pathlib import Path
import sys

# Agregar app al path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from app.rag.preparation import prepare_corpus

def main():
    print("🚀 Iniciando carga de datos a Qdrant...")
    prepare_corpus()
    print("✅ Datos cargados exitosamente!")

if __name__ == "__main__":
    main()
```

```bash
chmod +x backend/scripts/prepare_qdrant.py
```

---

## 🔧 PARTE 2: Adaptar Configuración de RAG

### Paso 2.1: Actualizar Variables de Entorno

Editar `backend/.env`:

```env
# Agregar estas variables
QDRANT_URL=https://tu-cluster.qdrant.io
QDRANT_API_KEY=tu_api_key_aqui
OPENAI_API_KEY=sk-...

# Configuración del RAG (opcional)
QDRANT_COLLECTION_NAME=csv_vademecum
QDRANT_TOP_K=3
QDRANT_SCORE_THRESHOLD=0.75
```

### Paso 2.2: Modificar config.py del RAG

Editar `backend/app/rag/config.py`:

```python
"""Configuración del módulo RAG."""

import os
from qdrant_client import QdrantClient

def ensure_env_variables():
    """Valida que existan las variables de entorno necesarias."""
    required = ["QDRANT_URL", "QDRANT_API_KEY", "OPENAI_API_KEY"]
    missing = [var for var in required if not os.getenv(var)]

    if missing:
        raise RuntimeError(
            f"Variables de entorno faltantes: {', '.join(missing)}\n"
            "Configúralas en backend/.env"
        )

def get_qdrant_client() -> QdrantClient:
    """Devuelve un cliente Qdrant configurado."""
    ensure_env_variables()
    return QdrantClient(
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY"),
    )

def get_qdrant_credentials() -> dict[str, str]:
    """Devuelve credenciales de Qdrant."""
    ensure_env_variables()
    return {
        "url": os.getenv("QDRANT_URL"),
        "api_key": os.getenv("QDRANT_API_KEY"),
    }

# Configuración
COLLECTION_NAME = os.getenv("QDRANT_COLLECTION_NAME", "csv_vademecum")
TOP_K = int(os.getenv("QDRANT_TOP_K", "3"))
SCORE_THRESHOLD = float(os.getenv("QDRANT_SCORE_THRESHOLD", "0.75"))
```

### Paso 2.3: Verificar preparation.py

Revisar `backend/app/rag/preparation.py` y asegurar que:

```python
def prepare_corpus():
    """Prepara y carga el corpus a Qdrant."""
    # Ruta al CSV
    csv_path = Path(__file__).parents[3] / "data" / "DrugData.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"No se encontró {csv_path}")

    # ... resto del código de preparación
```

---

## 🔄 PARTE 3: Actualizar rag_service.py

### Paso 3.1: Reemplazar Mock con Implementación Real

Editar `backend/app/services/rag_service.py`:

**ANTES (mock):**
```python
async def search_medicines(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Mock de búsqueda de medicamentos."""
    return [
        {
            "name": "Ibuprofeno 400mg",
            "price": 3500,
            "description": "Analgésico y antiinflamatorio",
            "score": 0.95
        }
        # ... más mocks
    ]
```

**DESPUÉS (real):**
```python
from app.rag.chain import search_medicine_rag
from app.rag.config import get_qdrant_client, COLLECTION_NAME

async def search_medicines(query: str, limit: int = 5) -> List[Dict[str, Any]]:
    """Búsqueda semántica de medicamentos usando RAG."""
    try:
        # Usar chain del módulo RAG
        results = search_medicine_rag(
            query=query,
            top_k=limit,
            collection_name=COLLECTION_NAME
        )

        # Formatear resultados
        return [
            {
                "name": result["name"],
                "price": result.get("price", 0),
                "description": result.get("description", ""),
                "presentation": result.get("presentation", ""),
                "laboratory": result.get("laboratory", ""),
                "score": result["score"]
            }
            for result in results
        ]

    except Exception as e:
        logger.error(f"Error en búsqueda RAG: {e}")
        # Fallback a mock si falla
        return _mock_search_medicines(query, limit)

def _mock_search_medicines(query: str, limit: int) -> List[Dict[str, Any]]:
    """Fallback cuando RAG no está disponible."""
    # ... mantener código de mock actual
```

### Paso 3.2: Agregar Función de Health Check

Agregar en `backend/app/services/rag_service.py`:

```python
async def check_rag_health() -> Dict[str, Any]:
    """Verifica que el servicio RAG esté funcionando."""
    try:
        client = get_qdrant_client()

        # Verificar colección
        collections = client.get_collections()
        collection_exists = any(
            c.name == COLLECTION_NAME
            for c in collections.collections
        )

        # Verificar conteo
        if collection_exists:
            count = client.count(COLLECTION_NAME)
            return {
                "status": "healthy",
                "collection": COLLECTION_NAME,
                "documents": count.count
            }
        else:
            return {
                "status": "error",
                "message": f"Colección {COLLECTION_NAME} no existe",
                "hint": "Ejecuta: python scripts/prepare_qdrant.py"
            }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }
```

---

## 📦 PARTE 4: Actualizar Dependencias

### Paso 4.1: Agregar Dependencias RAG

Editar `backend/requirements.txt`:

```txt
# Existing dependencies...
fastapi>=0.109.0
uvicorn>=0.27.0
langchain>=0.1.0
langgraph>=0.0.20

# RAG Dependencies (AGREGAR)
qdrant-client>=1.7.0
openai>=1.10.0
langchain-openai>=0.0.5
langchain-qdrant>=0.1.0
pandas>=2.0.0           # Para procesar CSV
```

### Paso 4.2: Instalar Nuevas Dependencias

```bash
cd backend
pip install -r requirements.txt
```

---

## 🧪 PARTE 5: Testing de Integración

### Paso 5.1: Cargar Datos a Qdrant

```bash
cd backend
python scripts/prepare_qdrant.py
```

**Salida esperada:**
```
🚀 Iniciando carga de datos a Qdrant...
📁 Leyendo DrugData.csv...
📊 Procesando 1,234 medicamentos...
🔄 Generando embeddings...
⬆️  Cargando a Qdrant (colección: csv_vademecum)...
✅ Datos cargados exitosamente!
```

### Paso 5.2: Probar Búsqueda RAG

Crear `backend/tests/test_rag_integration.py`:

```python
"""Tests de integración del RAG."""

import pytest
from app.services.rag_service import search_medicines, check_rag_health

@pytest.mark.asyncio
async def test_rag_health():
    """Verifica que el RAG esté operativo."""
    health = await check_rag_health()
    assert health["status"] == "healthy"
    assert health["documents"] > 0

@pytest.mark.asyncio
async def test_search_medicines():
    """Prueba búsqueda de medicamentos."""
    results = await search_medicines("ibuprofeno", limit=3)

    assert len(results) > 0
    assert "name" in results[0]
    assert "score" in results[0]
    assert results[0]["score"] > 0.5  # Relevancia mínima

@pytest.mark.asyncio
async def test_search_with_price():
    """Verifica que los resultados incluyan precio."""
    results = await search_medicines("paracetamol", limit=1)

    assert len(results) > 0
    assert "price" in results[0]
    assert results[0]["price"] > 0
```

Ejecutar tests:

```bash
pytest backend/tests/test_rag_integration.py -v
```

### Paso 5.3: Probar Endpoint de API

```bash
# Levantar servidor
cd backend
uvicorn app.main:app --reload
```

En otra terminal:

```bash
# Test de búsqueda de medicamentos
curl -X GET "http://localhost:8000/api/v1/medicines/search?q=ibuprofeno&limit=3"

# Deberías obtener resultados reales del RAG
```

---

## 🤖 PARTE 6: Referencia para LangGraph (Persona 1)

### Concepto: Agentes del Compañero vs LangGraph

**Proyecto del compañero (Swarm):**
```python
# 3 agentes con handoffs manuales
auxiliar_agent() → farmaceutico_agent() → doctor_agent()
```

**Tu proyecto (LangGraph) - Equivalencia:**
```python
# Nodos en el grafo
classifier → pharmacy_search | medicine_search | health_education → responder
```

### Paso 6.1: Crear Definición de Nodos

Crear `backend/app/services/langgraph_nodes.py`:

```python
"""Nodos del grafo de LangGraph.

Inspirado en el sistema de agentes del compañero.
"""

from typing import TypedDict, Literal
from langchain_core.messages import HumanMessage, AIMessage

# Estado del grafo
class AgentState(TypedDict):
    messages: list[HumanMessage | AIMessage]
    intent: Literal["greeting", "pharmacy", "medicine", "health", "unknown"]
    user_location: dict | None
    sources: list[dict]

# Nodo 1: Clasificador de intención
def classifier_node(state: AgentState) -> AgentState:
    """Determina la intención del usuario.

    Equivalente a la lógica de routing del compañero.
    """
    last_message = state["messages"][-1].content

    # Keywords de farmacias (similar a is_pharmacy_query del compañero)
    pharmacy_keywords = ["farmacia", "turno", "cerca", "abierta"]

    # Keywords de medicamentos (similar a is_medicine_query)
    medicine_keywords = ["medicamento", "precio", "ibuprofeno", "paracetamol"]

    if any(kw in last_message.lower() for kw in pharmacy_keywords):
        intent = "pharmacy"
    elif any(kw in last_message.lower() for kw in medicine_keywords):
        intent = "medicine"
    elif any(kw in last_message.lower() for kw in ["hola", "buenos días"]):
        intent = "greeting"
    else:
        intent = "health"

    return {**state, "intent": intent}

# Nodo 2: Búsqueda de farmacias
async def pharmacy_search_node(state: AgentState) -> AgentState:
    """Busca farmacias de turno.

    Equivalente a auxiliar_agent del compañero.
    """
    from app.services.minsal_client import get_pharmacies_on_duty

    location = state.get("user_location")
    pharmacies = await get_pharmacies_on_duty(
        lat=location.get("lat") if location else None,
        lon=location.get("lon") if location else None
    )

    response = f"Encontré {len(pharmacies)} farmacias de turno:\n"
    for p in pharmacies[:3]:
        response += f"- {p['name']}: {p['address']}\n"

    state["messages"].append(AIMessage(content=response))
    state["sources"] = pharmacies[:3]
    return state

# Nodo 3: Búsqueda de medicamentos (RAG)
async def medicine_search_node(state: AgentState) -> AgentState:
    """Busca información de medicamentos usando RAG.

    Equivalente a farmaceutico_agent del compañero.
    """
    from app.services.rag_service import search_medicines

    query = state["messages"][-1].content
    medicines = await search_medicines(query, limit=3)

    if medicines:
        response = "Encontré esta información:\n"
        for m in medicines:
            response += f"- {m['name']}: ${m['price']}\n"
            response += f"  {m['description']}\n"
    else:
        response = "No encontré medicamentos con ese nombre."

    state["messages"].append(AIMessage(content=response))
    state["sources"] = medicines
    return state

# Nodo 4: Educación en salud (con guardrails)
def health_education_node(state: AgentState) -> AgentState:
    """Responde preguntas generales de salud.

    Equivalente a doctor_agent del compañero.
    Incluye guardrails para NO dar recomendaciones.
    """
    # IMPORTANTE: Guardrails similares al compañero
    response = (
        "Puedo darte información general sobre salud, pero no puedo "
        "diagnosticar ni recetar medicamentos. Para consultas médicas, "
        "consulta con un profesional de la salud.\n\n"
        "¿En qué tema de salud general te puedo ayudar?"
    )

    state["messages"].append(AIMessage(content=response))
    return state

# Nodo 5: Responder con greeting
def greeting_node(state: AgentState) -> AgentState:
    """Saluda al usuario."""
    response = (
        "¡Hola! Soy tu asistente de farmacias. Puedo ayudarte con:\n"
        "- Buscar farmacias de turno 🏥\n"
        "- Información sobre medicamentos 💊\n"
        "- Preguntas generales de salud ❤️\n\n"
        "¿En qué te puedo ayudar?"
    )

    state["messages"].append(AIMessage(content=response))
    return state
```

### Paso 6.2: Crear Grafo de LangGraph

Crear `backend/app/services/langgraph_agent.py`:

```python
"""Agent principal de LangGraph."""

from langgraph.graph import StateGraph, END
from app.services.langgraph_nodes import (
    AgentState,
    classifier_node,
    pharmacy_search_node,
    medicine_search_node,
    health_education_node,
    greeting_node,
)

def route_after_classification(state: AgentState) -> str:
    """Router condicional basado en intención.

    Similar a la lógica de handoff del compañero.
    """
    intent = state["intent"]

    if intent == "greeting":
        return "greeting"
    elif intent == "pharmacy":
        return "pharmacy_search"
    elif intent == "medicine":
        return "medicine_search"
    else:
        return "health_education"

def build_agent():
    """Construye y retorna el grafo compilado."""

    # Crear grafo
    workflow = StateGraph(AgentState)

    # Agregar nodos (equivalente a los agentes del compañero)
    workflow.add_node("classifier", classifier_node)
    workflow.add_node("greeting", greeting_node)
    workflow.add_node("pharmacy_search", pharmacy_search_node)
    workflow.add_node("medicine_search", medicine_search_node)
    workflow.add_node("health_education", health_education_node)

    # Entry point
    workflow.set_entry_point("classifier")

    # Routing condicional (equivalente a handoffs del compañero)
    workflow.add_conditional_edges(
        "classifier",
        route_after_classification,
        {
            "greeting": "greeting",
            "pharmacy_search": "pharmacy_search",
            "medicine_search": "medicine_search",
            "health_education": "health_education",
        }
    )

    # Todos los nodos terminan después de responder
    workflow.add_edge("greeting", END)
    workflow.add_edge("pharmacy_search", END)
    workflow.add_edge("medicine_search", END)
    workflow.add_edge("health_education", END)

    # Compilar
    return workflow.compile()
```

### Paso 6.3: Actualizar agent_service.py

Editar `backend/app/services/agent_service.py`:

```python
from app.services.langgraph_agent import build_agent
from langchain_core.messages import HumanMessage

# Construir grafo (solo una vez)
agent = build_agent()

async def chat_with_agent(
    message: str,
    thread_id: str,
    user_location: dict | None = None
) -> Dict[str, Any]:
    """Procesa mensaje usando LangGraph agent."""

    # Preparar estado inicial
    initial_state = {
        "messages": [HumanMessage(content=message)],
        "intent": "unknown",
        "user_location": user_location,
        "sources": []
    }

    # Ejecutar grafo
    config = {"configurable": {"thread_id": thread_id}}
    result = await agent.ainvoke(initial_state, config=config)

    # Extraer respuesta
    last_message = result["messages"][-1]

    return {
        "response": last_message.content,
        "sources": result.get("sources", []),
        "intent": result.get("intent", "unknown")
    }
```

---

## ✅ Checklist de Integración

### Tareas Inmediatas (HOY)

- [ ] Clonar repositorio del compañero
- [ ] Copiar `DrugData.csv` a `backend/data/`
- [ ] Copiar módulo `rag_modulo3` a `backend/app/rag/`
- [ ] Crear script `prepare_qdrant.py`
- [ ] Actualizar `.env` con credenciales de Qdrant

### Tareas de Persona 2 (Esta Semana)

- [ ] Instalar dependencias RAG
- [ ] Ejecutar `prepare_qdrant.py` para cargar datos
- [ ] Actualizar `rag_service.py` (quitar mock)
- [ ] Ejecutar tests de integración RAG
- [ ] Verificar endpoint `/medicines/search`

### Tareas de Persona 1 (Esta Semana)

- [ ] Estudiar lógica de agentes del compañero
- [ ] Crear `langgraph_nodes.py` con nodos
- [ ] Crear `langgraph_agent.py` con grafo
- [ ] Actualizar `agent_service.py` para usar grafo real
- [ ] Testing con diferentes intenciones

### Tareas de Coordinación (Próxima Semana)

- [ ] Testing end-to-end del sistema integrado
- [ ] Ajustar prompts y thresholds
- [ ] Agregar features opcionales (geoloc, user tracking)
- [ ] Documentar cambios en `INTEGRATION.md`

---

## 🆘 Troubleshooting

### Problema: "No module named 'rag_modulo3'"

**Solución:**
```bash
# Asegurar que copiaste el módulo correctamente
ls backend/app/rag/__init__.py

# Verificar que __init__.py no esté vacío
cat backend/app/rag/__init__.py
```

### Problema: "Collection 'csv_vademecum' not found"

**Solución:**
```bash
# Ejecutar script de preparación
cd backend
python scripts/prepare_qdrant.py
```

### Problema: Errores de Qdrant en producción

**Solución:**
```python
# Agregar manejo de errores en rag_service.py
try:
    results = search_medicine_rag(query)
except Exception as e:
    logger.error(f"RAG error: {e}")
    # Fallback a mock
    results = _mock_search_medicines(query)
```

---

## 📊 Métricas de Éxito

Después de la integración, deberías tener:

✅ **RAG funcional:**
- Colección en Qdrant con >1,000 medicamentos
- Búsquedas con score > 0.75
- Tiempo de respuesta < 2s

✅ **LangGraph operativo:**
- Clasificación correcta de intenciones
- Routing a nodos apropiados
- Guardrails funcionando

✅ **API actualizada:**
- Endpoint `/medicines/search` con datos reales
- Health check mostrando RAG healthy
- Tests pasando

---

## 🎓 Recursos Adicionales

- **Qdrant Docs:** https://qdrant.tech/documentation/
- **LangGraph Tutorial:** https://langchain-ai.github.io/langgraph/tutorials/
- **Proyecto del compañero:** https://github.com/fsalfate1/proyecto_final_diplomado_compartir

---

**Siguiente paso:** Lee `ANALISIS_COMPARATIVO.md` para entender el contexto completo de la integración.
