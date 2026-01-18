# TODO List Actualizado - ChatBot Médico
**Fecha de actualización:** 2026-01-18
**Cambios:** Integración de componentes del proyecto del compañero

---

## 🎉 GRAN AVANCE: Componentes del Compañero Integrados

✅ **YA TENEMOS:**
- Dataset real de medicamentos (DrugData.csv) - 63KB
- Módulo RAG completo y funcional
- Script de preparación de datos para Qdrant
- Referencia clara para arquitectura de agentes

**Esto acelera el proyecto en ~1 semana** 🚀

---

## 🔴 CRÍTICO - Sprint 1 (Esta Semana)

### 🟦 TÚ (API + Frontend + Infraestructura)

#### ✅ COMPLETADO HOY
- [x] Clonar repositorio del compañero
- [x] Copiar DrugData.csv a `backend/data/`
- [x] Copiar módulo RAG a `backend/app/rag/`
- [x] Adaptar script de preparación
- [x] Integrar RAG en `rag_service.py`

#### ⏳ PENDIENTE (Esta Semana)
- [ ] **Setup completo de variables de entorno**
  ```bash
  # Agregar a backend/.env:
  QDRANT_URL=https://...
  QDRANT_API_KEY=...
  OPENAI_API_KEY=sk-...
  ```

- [ ] **Testing del stack completo**
  ```bash
  cd frontend && npm install
  cd ../backend && pip install -r requirements.txt
  cd ../deployment && docker-compose up -d
  ```

- [ ] **Implementar PostgreSQL checkpointer**
  - Archivo: `backend/app/utils/checkpointer.py`
  - Descomentar código de integración
  - Testing de persistencia

- [ ] **Coordinar con equipo**
  - Compartir ANALISIS_COMPARATIVO.md
  - Explicar integración del módulo RAG
  - Distribuir tareas actualizadas

---

### 🟧 PERSONA 2 (RAG + Tools) - TAREAS SIMPLIFICADAS ⚡

**BUENAS NOTICIAS:** El módulo RAG ya está 90% listo gracias al compañero.

#### 🎯 ALTA PRIORIDAD (Día 1-2)
- [ ] **Setup Qdrant Cloud**
  - Crear cuenta en https://cloud.qdrant.io
  - Crear cluster
  - Obtener URL y API key
  - Compartir credenciales para `.env`

- [ ] **Cargar datos a Qdrant**
  ```bash
  # Una vez tengas credenciales:
  cd backend
  python scripts/prepare_qdrant.py

  # Verificar:
  # - Colección 'csv_vademecum' creada
  # - ~1000+ documentos indexados
  ```

- [ ] **Verificar RAG funciona**
  ```python
  # Test rápido:
  from app.services.rag_service import rag_service
  results = await rag_service.search_medicines("ibuprofeno")
  print(results)
  ```

#### 🎯 MEDIA PRIORIDAD (Día 3-4)
- [ ] **Mejorar parsing de respuestas RAG**
  - Archivo: `backend/app/services/rag_service.py`
  - Método: `_parse_rag_response()`
  - Objetivo: Extraer múltiples medicamentos de la respuesta

- [ ] **Verificar MINSAL API**
  - Archivo: `backend/app/services/minsal_client.py`
  - Testing con API real
  - Manejo de errores y rate limits

#### 🎯 BAJA PRIORIDAD (Día 5)
- [ ] **Crear LangChain Tools** (para Persona 1)
  - Archivo: `backend/app/services/tools.py` (nuevo)
  - Tool 1: `buscar_medicamento(nombre: str)`
  - Tool 2: `buscar_farmacias_turno(comuna: str)`

**NOTA:** La mayor parte del trabajo RAG ya está hecho. Solo necesitas configurar Qdrant Cloud y cargar datos.

---

### 🟩 PERSONA 1 (LangGraph Agent)

**REFERENCIA DISPONIBLE:** Revisar sistema de agentes del compañero en:
- `../compañero_proyecto/app/rag_farmacias_medicamentos.py`

#### 🎯 ALTA PRIORIDAD (Día 1-3)
- [ ] **Estudiar referencia de agentes del compañero**
  - Arquitectura: 3 agentes (auxiliar, farmacéutico, doctor)
  - Routing: handoff entre agentes
  - Guardrails: rechazo de recomendaciones médicas

- [ ] **Diseñar arquitectura LangGraph**
  ```
  Nodos propuestos:
  1. classifier → determina intención
  2. pharmacy_search → busca farmacias
  3. medicine_search → busca medicamentos (RAG)
  4. health_education → respuestas generales + guardrails
  5. responder → genera respuesta final
  ```

- [ ] **Implementar grafo básico**
  - Archivo: `backend/app/services/langgraph_agent.py` (nuevo)
  - Definir `AgentState` (TypedDict)
  - Crear nodos básicos (sin tools primero)
  - Routing condicional

#### 🎯 MEDIA PRIORIDAD (Día 4-5)
- [ ] **Integrar checkpointer PostgreSQL**
  ```python
  from app.utils.checkpointer import get_checkpointer

  def build_agent():
      workflow = StateGraph(AgentState)
      # ... nodos y edges
      return workflow.compile(checkpointer=get_checkpointer())
  ```

- [ ] **Integrar tools de Persona 2**
  ```python
  from app.services.tools import buscar_medicamento, buscar_farmacias_turno

  tools = [buscar_medicamento, buscar_farmacias_turno]
  workflow.add_node("tools", ToolNode(tools))
  ```

#### 🎯 BAJA PRIORIDAD (Siguiente semana)
- [ ] **Implementar guardrails**
  - Detectar solicitudes de recomendaciones médicas
  - Rechazar apropiadamente
  - Referencia: `doctor_agente` del compañero

- [ ] **Testing del agent**
  - Unit tests por nodo
  - Integration tests del flujo completo
  - Testing de checkpointing

---

## 🟡 IMPORTANTE - Sprint 2 (Próxima Semana)

### Todos juntos

- [ ] **Integración completa**
  - [ ] Persona 1 entrega `langgraph_agent.py`
  - [ ] Persona 2 entrega tools funcionando
  - [ ] TÚ integras todo en `agent_service.py`

- [ ] **Testing End-to-End**
  - [ ] Flujo de farmacias completo
  - [ ] Flujo de medicamentos completo
  - [ ] Flujo de guardrails
  - [ ] Conversación multi-turn

- [ ] **Deploy a Producción**
  - [ ] Backend → Fly.io
  - [ ] Frontend → Vercel
  - [ ] PostgreSQL configurado
  - [ ] Variables de entorno en producción

---

## 🟢 NICE TO HAVE - Sprint 3 (Opcional)

### Features Adicionales

- [ ] **Geolocalización** (del compañero)
  - Frontend: Usar browser geolocation API
  - Backend: Buscar farmacias por coordenadas
  - Referencia: `static/geoloc.html` del compañero

- [ ] **User Tracking** (del compañero)
  - Persistir consultas por usuario
  - Analytics de uso
  - Historial de búsquedas

- [ ] **Mejoras de UI**
  - Mapa de farmacias
  - Cards de medicamentos
  - Dark mode
  - Responsive mobile

---

## 📊 Progreso Actualizado

```
ANTES (sin compañero):
Tu parte:              ████████████████░░  90%
Persona 1:             ░░░░░░░░░░░░░░░░░░   0%
Persona 2:             ░░░░░░░░░░░░░░░░░░   0%
TOTAL:                 ████░░░░░░░░░░░░░░  20%

AHORA (con compañero integrado):
Tu parte:              ██████████████████  95% ✅
Persona 1:             ░░░░░░░░░░░░░░░░░░   0%
Persona 2:             █████████░░░░░░░░░  50% ⚡ (módulo RAG listo!)
TOTAL:                 ████████░░░░░░░░░░  45% 🚀
```

**Avance real: +25% en un día** gracias a la integración del compañero.

---

## 🎯 Prioridades por Día

### Día 1 (HOY)
- ✅ TÚ: Integrar módulo RAG
- ⏳ Persona 2: Setup Qdrant Cloud
- ⏳ Persona 1: Estudiar referencia de agentes

### Día 2
- TÚ: Testing del stack completo
- Persona 2: Cargar datos a Qdrant
- Persona 1: Diseñar arquitectura LangGraph

### Día 3
- TÚ: Implementar checkpointer
- Persona 2: Verificar RAG + crear tools
- Persona 1: Implementar grafo básico

### Día 4-5
- Todos: Integración y testing conjunto

---

## 📝 Archivos Clave Nuevos

### Creados Hoy
```
backend/data/DrugData.csv                    ✅ Dataset de medicamentos
backend/app/rag/rag_modulo3/                 ✅ Módulo RAG completo
backend/scripts/prepare_qdrant.py            ✅ Script de carga
docs/ANALISIS_COMPARATIVO.md                 ✅ Análisis de integración
docs/GUIA_INTEGRACION_COMPAÑERO.md           ✅ Guía paso a paso
```

### Por Crear
```
backend/app/services/langgraph_agent.py      ⏳ Persona 1
backend/app/services/tools.py                ⏳ Persona 2
backend/app/services/langgraph_nodes.py      ⏳ Persona 1 (opcional)
```

---

## 🆘 Recursos y Ayuda

### Para Persona 2
- **Dataset:** Ya copiado en `backend/data/DrugData.csv`
- **Módulo RAG:** Revisar `backend/app/rag/rag_modulo3/`
- **Script:** Ejecutar `python backend/scripts/prepare_qdrant.py`
- **Docs:** `docs/GUIA_INTEGRACION_COMPAÑERO.md`

### Para Persona 1
- **Referencia:** Clonar compañero_proyecto y revisar `app/rag_farmacias_medicamentos.py`
- **Inspiración:** Sistema de 3 agentes con handoffs
- **Docs:** `docs/GUIA_INTEGRACION_COMPAÑERO.md` (sección "PARTE 6")
- **LangGraph:** https://langchain-ai.github.io/langgraph/

### Para TI
- **Análisis:** `docs/ANALISIS_COMPARATIVO.md`
- **Guía:** `docs/GUIA_INTEGRACION_COMPAÑERO.md`
- **Status:** `STATUS.md`

---

## ✅ Checklist Pre-Entrega (Actualizado)

### Funcionalidad Core
- [x] ✅ Estructura del proyecto
- [x] ✅ API REST funcionando
- [x] ✅ Frontend Next.js
- [x] ✅ Dataset de medicamentos
- [x] ✅ Módulo RAG integrado
- [ ] ⏳ RAG con datos en Qdrant (Persona 2, ~1 día)
- [ ] ⏳ LangGraph agent (Persona 1, ~3 días)
- [ ] ⏳ Checkpointer PostgreSQL (TÚ + Persona 1, ~1 día)
- [ ] ⏳ Deploy a producción (TÚ, ~1 día)

### Documentación
- [x] ✅ README completo
- [x] ✅ API docs
- [x] ✅ Guías de integración
- [x] ✅ Análisis comparativo
- [ ] ⏳ Informe final del proyecto

### Testing
- [ ] ⏳ Tests unitarios
- [ ] ⏳ Tests de integración
- [ ] ⏳ Tests end-to-end

---

## 🎉 Victoria Rápida

**Logro de hoy:**
- Integrado módulo RAG completo (ahorro: ~5 días de desarrollo)
- Dataset real disponible (ahorro: ~1 día de búsqueda/preparación)
- Referencia clara para agentes (ahorro: ~2 días de diseño)

**Total ahorrado: ~1 semana de trabajo** ⚡

---

## 📞 Comunicación del Equipo

**Meeting sugerido esta semana:**
- **Día 1 (HOY):** Kickoff - presentar integración del compañero (30 min)
- **Día 3:** Checkpoint - revisar progreso (30 min)
- **Día 5:** Integration meeting - unir componentes (1 hora)

**Canales:**
- Issues/blockers: Slack/Discord
- Código: GitHub PRs
- Decisiones: Documento compartido

---

**Próximo paso:** Lee `docs/PLAN_DE_ACCION.md` para el plan de ejecución detallado.
