# Plan de Acción - ChatBot Médico (3 Personas)
**Fecha:** 2026-01-18
**Timeline:** 2 semanas hasta entrega
**Estado:** Módulo RAG integrado - Listo para Sprint Final 🚀

---

## 🎯 Objetivo

Completar el chatbot médico integrando:
1. ✅ Módulo RAG del compañero (YA INTEGRADO)
2. ⏳ LangGraph agent conversacional
3. ⏳ Deploy a producción

---

## 📊 Estado Actual

### ✅ Lo que YA Tenemos
- [x] Backend FastAPI completo con endpoints
- [x] Frontend Next.js funcional
- [x] **Dataset real de medicamentos (DrugData.csv)**
- [x] **Módulo RAG completo y probado**
- [x] **Script de preparación de datos**
- [x] Configs de deployment (Fly.io + Vercel)
- [x] Documentación completa

### ⏳ Lo que Falta
- [ ] Cargar datos a Qdrant Cloud (Persona 2, ~1 día)
- [ ] Implementar LangGraph agent (Persona 1, ~3 días)
- [ ] Testing de integración (Equipo, ~1 día)
- [ ] Deploy a producción (TÚ, ~1 día)

**Progreso: 45% → 100% en 2 semanas** ✅ Factible

---

## 👥 Responsabilidades Actualizadas

### 🟦 TÚ - Coordinador + API + Deploy
**Rol:** Integración y orquestación
**Tiempo estimado:** 3-4 días distribuidos

**Tareas:**
1. ✅ Integrar módulo RAG del compañero
2. ⏳ Setup PostgreSQL checkpointer
3. ⏳ Integrar componentes del equipo
4. ⏳ Testing end-to-end
5. ⏳ Deploy a producción

### 🟧 Persona 2 - RAG + Tools
**Rol:** Búsqueda semántica y herramientas
**Tiempo estimado:** 2-3 días

**BUENAS NOTICIAS:** 80% del trabajo ya está hecho por el compañero.

**Tareas:**
1. Setup Qdrant Cloud (~2 horas)
2. Cargar datos con script (~1 hora)
3. Verificar RAG funciona (~2 horas)
4. Crear LangChain Tools (~3 horas)
5. Optimizar parsing de respuestas (~2 horas)

### 🟩 Persona 1 - LangGraph Agent
**Rol:** Lógica conversacional y routing
**Tiempo estimado:** 3-4 días

**VENTAJA:** Sistema de referencia claro del compañero

**Tareas:**
1. Estudiar arquitectura del compañero (~3 horas)
2. Diseñar grafo LangGraph (~3 horas)
3. Implementar nodos y routing (~8 horas)
4. Integrar checkpointer (~2 horas)
5. Testing y refinamiento (~4 horas)

---

## 📅 Timeline Detallado (2 Semanas)

### SEMANA 1 - Desarrollo e Integración

#### Lunes (Día 1) - Kickoff
```
09:00 - 09:30  📞 Meeting: Presentar integración del compañero
09:30 - 12:00  🔧 Trabajo individual:
               • TÚ: Testing del stack local
               • P2: Setup Qdrant Cloud
               • P1: Estudiar referencia de agentes

14:00 - 17:00  🔧 Trabajo individual:
               • TÚ: Implementar checkpointer
               • P2: Cargar datos a Qdrant
               • P1: Diseñar arquitectura LangGraph

Entregables EOD:
✅ Qdrant Cloud operativo con datos (P2)
✅ Diseño de grafo documentado (P1)
✅ Checkpointer funcionando (TÚ)
```

#### Martes (Día 2) - Implementación Core
```
09:00 - 12:00  🔧 Trabajo individual:
               • TÚ: Coordinar integraciones
               • P2: Crear LangChain Tools
               • P1: Implementar nodos básicos

14:00 - 17:00  🔧 Trabajo individual:
               • TÚ: Testing de RAG service
               • P2: Verificar MINSAL API
               • P1: Implementar routing

Entregables EOD:
✅ Tools funcionando (P2)
✅ Grafo básico implementado (P1)
✅ RAG verificado end-to-end (TÚ)
```

#### Miércoles (Día 3) - Integración Parcial
```
09:00 - 09:30  📞 Checkpoint: Revisar progreso

09:30 - 12:00  🔧 Trabajo individual:
               • TÚ: Preparar interfaces de integración
               • P2: Entregar tools a P1
               • P1: Integrar tools en grafo

14:00 - 17:00  🔄 Integración:
               • P1 + P2: Testing de tools con grafo
               • TÚ: Preparar agent_service para integración

17:00 - 17:30  📞 Quick sync: Resolver blockers

Entregables EOD:
✅ Tools integrados en grafo (P1)
✅ Testing básico pasando (P2)
```

#### Jueves (Día 4) - Refinamiento
```
09:00 - 12:00  🔧 Trabajo individual:
               • TÚ: Actualizar agent_service
               • P2: Mejorar parsing de respuestas RAG
               • P1: Implementar guardrails

14:00 - 17:00  🔧 Trabajo individual:
               • TÚ: Testing de endpoints
               • P2: Optimizaciones de performance
               • P1: Testing del agent completo

Entregables EOD:
✅ Agent completo (P1)
✅ Optimizaciones aplicadas (P2)
```

#### Viernes (Día 5) - Integration Day
```
09:00 - 12:00  🔄 Integración total:
               • TÚ: Integrar agent en API
               • P1: Ayudar con integración
               • P2: Testing de RAG en sistema completo

14:00 - 17:00  🧪 Testing End-to-End:
               • Todos: Testing conjunto
               • Flujo de farmacias
               • Flujo de medicamentos
               • Conversación multi-turn
               • Guardrails

17:00 - 18:00  📞 Retro: Bugs encontrados y plan siguiente semana

Entregables EOD:
✅ Sistema integrado funcionando
✅ Lista de bugs priorizados
```

### SEMANA 2 - Testing y Deploy

#### Lunes (Día 6) - Bug Fixing
```
Todo el día: Fix de bugs críticos del testing E2E
```

#### Martes (Día 7) - Preparar Deploy
```
• TÚ: Configurar Fly.io y Vercel
• P1 + P2: Documentación y testing adicional
```

#### Miércoles (Día 8) - Deploy a Producción
```
09:00 - 12:00  • Deploy backend a Fly.io
14:00 - 17:00  • Deploy frontend a Vercel
17:00 - 18:00  • Testing en producción
```

#### Jueves-Viernes (Día 9-10) - Documentación Final
```
• Informe del proyecto
• Video demo
• Documentación técnica final
```

---

## 🔥 Tareas por Persona (Detalle)

### 🟦 TÚ - Checklist Completa

#### Semana 1
- [x] Día 1: Integrar módulo RAG del compañero
- [x] Día 1: Crear script adapt prepare_qdrant.py
- [ ] Día 1: Implementar checkpointer PostgreSQL
- [ ] Día 1: Testing del stack local completo
- [ ] Día 2: Coordinar interfaces entre P1 y P2
- [ ] Día 2: Testing de RAG service
- [ ] Día 3: Preparar agent_service para integración
- [ ] Día 4: Integrar agent de P1 en agent_service
- [ ] Día 4: Testing de endpoints con agent real
- [ ] Día 5: Coordinar testing E2E

#### Semana 2
- [ ] Día 6: Fix bugs críticos
- [ ] Día 7: Setup Fly.io + PostgreSQL
- [ ] Día 7: Setup Vercel
- [ ] Día 8: Deploy backend
- [ ] Día 8: Deploy frontend
- [ ] Día 8: Verificar en producción
- [ ] Día 9-10: Documentación final

### 🟧 Persona 2 - Checklist Completa

#### Semana 1
- [ ] Día 1 AM: Crear cuenta en Qdrant Cloud
- [ ] Día 1 AM: Crear cluster y obtener credenciales
- [ ] Día 1 PM: Configurar .env con credenciales
- [ ] Día 1 PM: Ejecutar prepare_qdrant.py
- [ ] Día 1 PM: Verificar colección creada
- [ ] Día 2 AM: Crear backend/app/services/tools.py
- [ ] Día 2 AM: Implementar tool buscar_medicamento
- [ ] Día 2 AM: Implementar tool buscar_farmacias_turno
- [ ] Día 2 PM: Verificar MINSAL API funciona
- [ ] Día 2 PM: Testing básico de tools
- [ ] Día 3 AM: Entregar tools a P1
- [ ] Día 3 PM: Testing conjunto con P1
- [ ] Día 4: Mejorar _parse_rag_response
- [ ] Día 4: Optimizaciones de performance
- [ ] Día 5: Testing E2E con equipo

#### Semana 2
- [ ] Día 6: Fix bugs del RAG
- [ ] Día 7-10: Documentación y testing adicional

### 🟩 Persona 1 - Checklist Completa

#### Semana 1
- [ ] Día 1 AM: Clonar proyecto del compañero
- [ ] Día 1 AM: Estudiar app/rag_farmacias_medicamentos.py
- [ ] Día 1 PM: Diseñar arquitectura de nodos LangGraph
- [ ] Día 1 PM: Documentar diseño para el equipo
- [ ] Día 2 AM: Crear backend/app/services/langgraph_agent.py
- [ ] Día 2 AM: Definir AgentState (TypedDict)
- [ ] Día 2 PM: Implementar classifier_node
- [ ] Día 2 PM: Implementar nodos básicos (greeting, etc)
- [ ] Día 3 AM: Recibir tools de P2
- [ ] Día 3 AM: Integrar tools en grafo
- [ ] Día 3 PM: Testing de tools con grafo
- [ ] Día 4 AM: Implementar guardrails
- [ ] Día 4 PM: Integrar checkpointer
- [ ] Día 4 PM: Testing completo del agent
- [ ] Día 5 AM: Ayudar con integración en API
- [ ] Día 5 PM: Testing E2E con equipo

#### Semana 2
- [ ] Día 6: Fix bugs del agent
- [ ] Día 7-10: Documentación y testing adicional

---

## 🔧 Setup Inicial (Para Todos)

### 1. Clonar Proyecto del Compañero (Referencia)
```bash
cd ..
git clone https://github.com/fsalfate1/proyecto_final_diplomado_compartir compañero_proyecto
```

### 2. Instalar Dependencias

**Backend:**
```bash
cd backend
pip install -r requirements.txt
```

**Frontend:**
```bash
cd frontend
npm install
```

### 3. Configurar Variables de Entorno

**Backend (.env):**
```env
# OpenAI
OPENAI_API_KEY=sk-...

# Qdrant (Persona 2 provee)
QDRANT_URL=https://...
QDRANT_API_KEY=...

# PostgreSQL
DATABASE_URL=postgresql://user:pass@localhost:5432/chatbot

# Config
QDRANT_COLLECTION_NAME=csv_vademecum
```

**Frontend (.env.local):**
```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

### 4. Levantar Stack Local

```bash
# Terminal 1: PostgreSQL
cd deployment
docker-compose up -d postgres

# Terminal 2: Backend
cd backend
uvicorn app.main:app --reload

# Terminal 3: Frontend
cd frontend
npm run dev
```

---

## 📞 Comunicación

### Meetings Programados

| Día | Hora | Tipo | Duración | Objetivo |
|-----|------|------|----------|----------|
| Lun | 09:00 | Kickoff | 30 min | Presentar plan |
| Mié | 09:00 | Checkpoint | 30 min | Revisar progreso |
| Mié | 17:00 | Sync | 15 min | Resolver blockers |
| Vie | 17:00 | Retro | 60 min | Testing E2E + retro |

### Canales
- **Urgente:** Slack/WhatsApp
- **Código:** GitHub (crear branch por feature)
- **Decisiones:** Documento compartido
- **Bugs:** GitHub Issues

---

## 🎯 Definición de "Done"

### Para el Proyecto Completo
- [ ] Usuario puede preguntar por farmacias y recibe respuesta correcta
- [ ] Usuario puede preguntar por medicamentos y recibe info del RAG
- [ ] Guardrails rechaza recomendaciones médicas
- [ ] Conversaciones persisten (checkpointer)
- [ ] Deploy funcionando en producción
- [ ] Documentación completa
- [ ] Tests E2E pasando

### Para Cada Componente

**RAG (Persona 2):**
- [ ] Qdrant Cloud con datos cargados
- [ ] Búsqueda retorna resultados relevantes
- [ ] Tools funcionando correctamente
- [ ] MINSAL API integrada

**Agent (Persona 1):**
- [ ] Grafo LangGraph compilando sin errores
- [ ] Routing correcto entre nodos
- [ ] Guardrails funcionando
- [ ] Checkpointer integrado
- [ ] Testing unitario pasando

**Integración (TÚ):**
- [ ] Agent integrado en API
- [ ] Endpoints retornando respuestas correctas
- [ ] Frontend mostrando datos correctamente
- [ ] Deploy exitoso
- [ ] Documentación actualizada

---

## 🚨 Plan de Contingencia

### Si Persona 2 se atrasa
- Usar mock mientras tanto
- TÚ puedes ayudar con Qdrant setup
- Priorizar tools sobre optimizaciones

### Si Persona 1 se atrasa
- Usar agent_service con mock
- Implementar grafo simplificado primero
- Agregar features incrementalmente

### Si hay bugs en integración
- Dedicar todo el Día 6 a bug fixing
- Posponer features nice-to-have
- Priorizar flujos críticos

---

## 📚 Recursos Clave

### Documentación del Proyecto
- `README.md` - Overview
- `QUICKSTART.md` - Setup inicial
- `docs/TODO_ACTUALIZADO.md` - Tareas detalladas
- `docs/ANALISIS_COMPARATIVO.md` - Comparación con compañero
- `docs/GUIA_INTEGRACION_COMPAÑERO.md` - Guía técnica

### Documentación Externa
- **LangGraph:** https://langchain-ai.github.io/langgraph/
- **Qdrant:** https://qdrant.tech/documentation/
- **FastAPI:** https://fastapi.tiangolo.com
- **Next.js:** https://nextjs.org/docs

### Código de Referencia
- Proyecto compañero: `../compañero_proyecto/`
- Módulo RAG: `backend/app/rag/rag_modulo3/`
- Dataset: `backend/data/DrugData.csv`

---

## ✅ Quick Wins para Hoy

### Persona 2 (2 horas)
1. Crear cuenta en Qdrant Cloud (15 min)
2. Crear cluster y obtener credenciales (15 min)
3. Configurar .env (5 min)
4. Ejecutar prepare_qdrant.py (30 min)
5. Verificar que funciona (30 min)

### Persona 1 (2 horas)
1. Clonar proyecto compañero (5 min)
2. Leer rag_farmacias_medicamentos.py (45 min)
3. Diseñar arquitectura de nodos (60 min)
4. Documentar diseño (10 min)

### TÚ (2 horas)
1. Meeting con equipo presentando plan (30 min)
2. Setup PostgreSQL local (30 min)
3. Testing del stack completo (30 min)
4. Implementar checkpointer (30 min)

---

## 🎉 Motivación

**Ya llevamos 45% de avance** gracias a:
- Tu trabajo previo en la estructura
- La integración del módulo RAG del compañero
- Dataset real disponible

**Faltan solo 2 semanas** para tener un proyecto completo y funcional.

**El trabajo más difícil (RAG) ya está hecho.** Solo falta orquestar las piezas.

---

## 📧 Punto de Contacto

**Coordinador del proyecto:** TÚ
**Para dudas técnicas:**
- RAG/Tools: Persona 2
- LangGraph: Persona 1
- API/Deploy: TÚ

---

**¡Vamos con todo! 🚀**

Siguiente paso: Cada persona lee su sección y confirma que está clara en las tareas.
