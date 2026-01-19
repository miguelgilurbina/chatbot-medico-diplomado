# TODO - Deploy Solo (Una Persona)
**Fecha:** 2026-01-18
**Objetivo:** Proyecto desplegado y funcional en producción
**Timeline:** 5-7 días de trabajo

---

## 🎯 Objetivo Final

**Tener un chatbot médico funcional deployado que:**
- ✅ Responda preguntas sobre medicamentos usando RAG
- ✅ Busque farmacias de turno usando API MINSAL
- ✅ Tenga conversaciones persistentes
- ✅ Esté deployado en producción (Fly.io + Vercel)
- ✅ Sea estable y usable

---

## 📊 Estrategia

### Prioridades

**MUST HAVE (Crítico):**
1. RAG funcional con Qdrant
2. API MINSAL funcionando
3. Agent básico (puede ser simple)
4. Frontend conectado
5. Deploy a producción

**NICE TO HAVE (Opcional):**
- Checkpointer PostgreSQL (usar memoria en su lugar)
- LangGraph complejo (implementar versión simple)
- Tests exhaustivos (hacer básicos)
- Features extras (dejar para v2)

### Enfoque

**Simplicidad sobre perfección:**
- Agent simple que funcione > Agent complejo sin terminar
- RAG básico funcionando > RAG optimizado sin deploy
- Deploy rápido > Deploy perfecto

---

## 📅 Plan de 7 Días

### **DÍA 1: Setup y RAG** 🔴 CRÍTICO

#### Morning (3-4 horas)
- [ ] **Setup Qdrant Cloud** (30 min)
  ```bash
  # 1. Crear cuenta en https://cloud.qdrant.io
  # 2. Crear cluster
  # 3. Obtener URL y API key
  ```

- [ ] **Configurar variables de entorno** (15 min)
  ```bash
  # Editar backend/.env
  OPENAI_API_KEY=sk-...
  QDRANT_URL=https://...
  QDRANT_API_KEY=...
  ```

- [ ] **Cargar datos a Qdrant** (1 hora)
  ```bash
  cd backend
  python scripts/prepare_qdrant.py
  # Verificar: ~1000 documentos en Qdrant Cloud
  ```

- [ ] **Testing RAG localmente** (1 hora)
  ```bash
  # Crear backend/test_rag.py
  # Probar búsqueda de medicamentos
  # Verificar respuestas
  ```

#### Afternoon (3-4 horas)
- [ ] **Actualizar requirements.txt** (15 min)
  ```bash
  # Agregar dependencias RAG si faltan:
  # qdrant-client
  # langchain-openai
  # langchain-qdrant
  ```

- [ ] **Verificar rag_service funciona** (1 hora)
  ```bash
  # Testing del servicio
  # Verificar que no esté en mock mode
  # Probar endpoint /medicines/search
  ```

- [ ] **Crear health check para RAG** (30 min)
  ```python
  # Endpoint GET /api/v1/health/rag
  # Verificar conexión Qdrant
  # Verificar datos cargados
  ```

- [ ] **Documentar setup de Qdrant** (30 min)
  ```bash
  # Actualizar docs con credenciales
  # Screenshots de Qdrant Cloud
  ```

**Entregable Día 1:** ✅ RAG funcionando con datos reales

---

### **DÍA 2: Agent Simple** 🔴 CRÍTICO

#### Morning (3-4 horas)
- [ ] **Decisión de arquitectura** (30 min)
  ```
  Opción A: LangGraph completo (3-4 días)
  Opción B: Agent simple con LangChain (1 día) ← RECOMENDADO

  Elegir Opción B para deploy rápido
  ```

- [ ] **Implementar agent simple** (2 horas)
  ```python
  # backend/app/services/simple_agent.py

  # Agent que:
  # 1. Clasifica intención (farmacia vs medicamento)
  # 2. Llama tool apropiado
  # 3. Genera respuesta

  # Sin LangGraph, usar LangChain básico
  ```

- [ ] **Crear tools para el agent** (1 hora)
  ```python
  # backend/app/services/tools.py

  @tool
  def buscar_medicamento(query: str) -> str:
      # Llama rag_service

  @tool
  def buscar_farmacias(comuna: str) -> str:
      # Llama minsal_client
  ```

#### Afternoon (3-4 horas)
- [ ] **Integrar agent en agent_service.py** (1 hora)
  ```python
  # Reemplazar mock con agent simple
  # Mantener interfaz existente
  ```

- [ ] **Testing del agent** (1 hora)
  ```bash
  # Probar clasificación de intención
  # Probar llamada a tools
  # Probar generación de respuestas
  ```

- [ ] **Implementar guardrails básicos** (1 hora)
  ```python
  # Detectar solicitudes de recomendaciones médicas
  # Rechazar apropiadamente
  # Mensaje educado
  ```

- [ ] **Testing end-to-end API** (1 hora)
  ```bash
  # POST /api/v1/chat
  # Probar diferentes queries
  # Verificar respuestas
  ```

**Entregable Día 2:** ✅ Agent básico funcionando

---

### **DÍA 3: Persistencia y Frontend** 🟡 IMPORTANTE

#### Morning (3-4 horas)
- [ ] **Decisión sobre persistencia** (15 min)
  ```
  Opción A: PostgreSQL checkpointer (2 días setup)
  Opción B: Memoria simple (1 hora) ← RECOMENDADO para v1

  Elegir Opción B, migrar a PostgreSQL en v2
  ```

- [ ] **Implementar persistencia en memoria** (1 hora)
  ```python
  # backend/app/services/memory_store.py

  # Dict simple en memoria:
  # {session_id: [mensajes]}
  # Suficiente para MVP
  ```

- [ ] **Integrar memoria en agent_service** (30 min)
  ```python
  # Agregar historial a llamadas del agent
  # Mantener contexto en conversación
  ```

- [ ] **Testing de conversación multi-turn** (1 hora)
  ```bash
  # Probar que recuerda contexto
  # Probar múltiples mensajes
  ```

#### Afternoon (3-4 horas)
- [ ] **Setup frontend localmente** (30 min)
  ```bash
  cd frontend
  npm install
  npm run dev
  ```

- [ ] **Configurar .env.local** (15 min)
  ```env
  NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
  ```

- [ ] **Testing frontend + backend** (1 hora)
  ```bash
  # Terminal 1: Backend
  cd backend && uvicorn app.main:app --reload

  # Terminal 2: Frontend
  cd frontend && npm run dev

  # Probar conversación en http://localhost:3000
  ```

- [ ] **Fix CORS si es necesario** (30 min)
  ```python
  # backend/app/main.py
  # Verificar configuración CORS
  ```

- [ ] **Testing completo del flujo** (1 hora)
  ```
  - Preguntar por medicamento
  - Preguntar por farmacia
  - Conversación multi-turn
  - Guardrails
  ```

**Entregable Día 3:** ✅ Sistema completo funcionando localmente

---

### **DÍA 4: Preparar Deploy** 🟡 IMPORTANTE

#### Morning (3-4 horas)
- [ ] **Preparar backend para producción** (1 hora)
  ```python
  # Revisar app/main.py
  # Configurar logging
  # Configurar CORS para producción
  # Environment variables
  ```

- [ ] **Crear requirements.txt final** (30 min)
  ```bash
  cd backend
  pip freeze > requirements.txt
  # Verificar que estén todas las deps
  ```

- [ ] **Testing del Dockerfile** (1 hora)
  ```bash
  cd backend
  docker build -t chatbot-backend .
  docker run -p 8000:8000 chatbot-backend
  # Verificar que funciona
  ```

- [ ] **Preparar scripts de deploy** (1 hour)
  ```bash
  # Scripts para deploy automatizado
  # Variables de entorno para producción
  ```

#### Afternoon (3-4 horas)
- [ ] **Setup Fly.io** (1 hora)
  ```bash
  # Instalar flyctl si no está
  # fly auth login
  # fly launch (backend)
  ```

- [ ] **Configurar secrets en Fly.io** (30 min)
  ```bash
  fly secrets set OPENAI_API_KEY=sk-...
  fly secrets set QDRANT_URL=https://...
  fly secrets set QDRANT_API_KEY=...
  ```

- [ ] **Primera prueba de deploy backend** (1 hora)
  ```bash
  fly deploy
  # Testing en URL de Fly.io
  ```

- [ ] **Fix errores de deploy** (1 hora)
  ```
  # Revisar logs
  # Ajustar configuración
  # Re-deploy
  ```

**Entregable Día 4:** ✅ Backend deployado en Fly.io

---

### **DÍA 5: Deploy Frontend** 🟡 IMPORTANTE

#### Morning (3-4 horas)
- [ ] **Configurar Vercel** (30 min)
  ```bash
  cd frontend
  npm install -g vercel
  vercel login
  ```

- [ ] **Configurar variables de entorno en Vercel** (15 min)
  ```env
  NEXT_PUBLIC_API_URL=https://tu-app.fly.dev/api/v1
  ```

- [ ] **Deploy a Vercel** (30 min)
  ```bash
  vercel deploy --prod
  ```

- [ ] **Testing frontend en producción** (1 hora)
  ```
  # Abrir URL de Vercel
  # Probar conversación
  # Verificar conexión con backend
  ```

- [ ] **Fix CORS en backend si es necesario** (1 hour)
  ```python
  # Agregar dominio de Vercel a allowed origins
  # Re-deploy backend
  ```

#### Afternoon (3-4 horas)
- [ ] **Testing end-to-end en producción** (2 horas)
  ```
  Casos de prueba:
  - Pregunta sobre medicamento
  - Pregunta sobre farmacia
  - Conversación multi-turn
  - Guardrails (recomendación médica)
  - Errores de red
  - Mensajes vacíos
  - Sesiones múltiples
  ```

- [ ] **Documentar URLs de producción** (30 min)
  ```markdown
  # Backend: https://...fly.dev
  # Frontend: https://...vercel.app
  # Qdrant: https://...qdrant.io
  ```

- [ ] **Crear README de producción** (30 min)
  ```markdown
  # URLs, credenciales, troubleshooting
  ```

**Entregable Día 5:** ✅ Sistema completo en producción

---

### **DÍA 6: Estabilidad y Mejoras** 🟢 MEJORAS

#### Morning (3-4 horas)
- [ ] **Monitoring básico** (1 hora)
  ```python
  # Agregar logging estructurado
  # Health checks completos
  # Error tracking
  ```

- [ ] **Mejorar manejo de errores** (1 hora)
  ```python
  # Try-catch en llamadas a Qdrant
  # Fallbacks cuando falla RAG
  # Mensajes de error user-friendly
  ```

- [ ] **Optimizar respuestas** (1 hora)
  ```python
  # Ajustar prompts
  # Mejorar formato de respuestas
  # Agregar fuentes en respuestas
  ```

#### Afternoon (3-4 horas)
- [ ] **Mejorar UI** (2 horas)
  ```tsx
  // Indicador de typing
  // Mejor display de fuentes
  // Loading states
  // Error messages
  ```

- [ ] **Testing de carga** (1 hora)
  ```bash
  # Probar múltiples usuarios
  # Verificar rendimiento
  # Identificar bottlenecks
  ```

- [ ] **Fix bugs encontrados** (1 hora)
  ```
  # Resolver issues críticos
  # Ajustar configuración
  ```

**Entregable Día 6:** ✅ Sistema estable y mejorado

---

### **DÍA 7: Documentación y Entrega** 🟢 FINALIZACIÓN

#### Morning (3-4 horas)
- [ ] **Documentación completa** (2 horas)
  ```markdown
  # README.md
  # Guía de usuario
  # Guía de desarrollo
  # Troubleshooting
  # Arquitectura
  ```

- [ ] **Video demo** (1 hora)
  ```
  # Grabar demo de 5-10 min
  # Mostrar features principales
  # Explicar arquitectura
  ```

#### Afternoon (3-4 horas)
- [ ] **Testing final completo** (2 horas)
  ```
  # Todos los flujos
  # Edge cases
  # Performance
  # UX
  ```

- [ ] **Cleanup del código** (1 hora)
  ```
  # Remover console.logs
  # Remover código comentado
  # Formatear código
  ```

- [ ] **Commit y tag final** (30 min)
  ```bash
  git add .
  git commit -m "release: v1.0.0 - MVP funcional"
  git tag v1.0.0
  git push origin develop --tags
  ```

**Entregable Día 7:** ✅ Proyecto completo entregable

---

## 🔥 Quick Reference por Día

| Día | Entregable | Tiempo | Prioridad |
|-----|------------|--------|-----------|
| 1 | RAG funcionando | 6-8h | 🔴 Crítico |
| 2 | Agent básico | 6-8h | 🔴 Crítico |
| 3 | Sistema local completo | 6-8h | 🔴 Crítico |
| 4 | Backend en producción | 6-8h | 🟡 Importante |
| 5 | Frontend en producción | 6-8h | 🟡 Importante |
| 6 | Mejoras y estabilidad | 6-8h | 🟢 Opcional |
| 7 | Documentación y entrega | 6-8h | 🟢 Opcional |

**Total:** 42-56 horas de trabajo (~1 semana full-time o 2 semanas part-time)

---

## 🎯 Versión Mínima Viable (MVP)

Si tienes **menos tiempo**, enfócate en días 1-5:

### MVP en 5 días (30-40 horas):

```
Día 1: Setup RAG ✅
Día 2: Agent simple ✅
Día 3: Sistema local ✅
Día 4: Deploy backend ✅
Día 5: Deploy frontend ✅

= Proyecto funcional en producción
```

**Dejar para v2:**
- Persistencia PostgreSQL
- LangGraph completo
- Tests exhaustivos
- UI avanzada
- Monitoring avanzado

---

## 📝 Decisiones Técnicas Simplificadas

### 1. Agent: Simple vs LangGraph

**Elegir: Agent Simple**

```python
# backend/app/services/simple_agent.py

from langchain.agents import initialize_agent, Tool
from langchain_openai import ChatOpenAI

def create_simple_agent():
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.1)

    tools = [
        Tool(
            name="buscar_medicamento",
            func=buscar_medicamento_tool,
            description="Busca información sobre medicamentos"
        ),
        Tool(
            name="buscar_farmacia",
            func=buscar_farmacia_tool,
            description="Busca farmacias de turno"
        )
    ]

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent="chat-conversational-react-description",
        verbose=True
    )

    return agent
```

**Razones:**
- ✅ Implementación en 2-3 horas
- ✅ Funcional desde día 1
- ✅ Fácil de debuggear
- ✅ Migración a LangGraph después si quieres

### 2. Persistencia: PostgreSQL vs Memoria

**Elegir: Memoria para MVP**

```python
# backend/app/services/memory_store.py

from typing import Dict, List

class SimpleMemoryStore:
    def __init__(self):
        self.sessions: Dict[str, List[dict]] = {}

    def add_message(self, session_id: str, message: dict):
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        self.sessions[session_id].append(message)

    def get_history(self, session_id: str) -> List[dict]:
        return self.sessions.get(session_id, [])

# Global instance
memory_store = SimpleMemoryStore()
```

**Razones:**
- ✅ Implementación en 30 minutos
- ✅ Suficiente para demo
- ✅ Sin dependencias externas
- ⚠️ Se pierde al reiniciar (OK para MVP)

### 3. Testing: Exhaustivo vs Básico

**Elegir: Testing Básico**

```python
# backend/test_basic.py

async def test_rag():
    results = await rag_service.search_medicines("ibuprofeno")
    assert len(results) > 0
    assert "ibuprofeno" in results[0]["description"].lower()

async def test_agent():
    response = await agent_service.chat(
        user_id="test",
        message="¿Qué es el ibuprofeno?",
        session_id="test_session"
    )
    assert response["answer"]
    assert len(response["answer"]) > 10

# Ejecutar manualmente, no automatizado
```

**Razones:**
- ✅ Verifica funcionalidad básica
- ✅ Rápido de escribir
- ✅ Suficiente para validar
- ⚠️ No cubre edge cases (OK para MVP)

---

## 🚨 Posibles Problemas y Soluciones

### Problema 1: Qdrant tarda mucho en cargar datos

**Solución:**
```python
# Cargar por lotes más pequeños
# Ajustar prepare_qdrant.py
# Usar batch_size=50 en vez de 100
```

### Problema 2: OpenAI API es costoso

**Solución:**
```python
# Usar gpt-4o-mini en vez de gpt-4o
# Limitar longitud de contexto
# Cachear respuestas comunes
```

### Problema 3: CORS errors en producción

**Solución:**
```python
# backend/app/main.py
app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://tu-app.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### Problema 4: Deploy falla en Fly.io

**Solución:**
```bash
# Ver logs
fly logs

# Verificar Dockerfile
# Verificar requirements.txt
# Verificar variables de entorno
fly secrets list
```

### Problema 5: Frontend no conecta con backend

**Solución:**
```bash
# Verificar URL en .env.local
# Verificar CORS en backend
# Usar Network tab en browser dev tools
# Verificar que backend esté up
```

---

## ✅ Checklist Final de Deploy

### Backend
- [ ] Qdrant Cloud configurado con datos
- [ ] OpenAI API key válida
- [ ] RAG service funcionando (no en mock mode)
- [ ] Agent implementado
- [ ] Tools funcionando
- [ ] Guardrails implementados
- [ ] Health checks pasando
- [ ] Dockerfile builds correctamente
- [ ] Deploy a Fly.io exitoso
- [ ] Backend responde en URL pública

### Frontend
- [ ] npm install sin errores
- [ ] npm run dev funciona localmente
- [ ] Conecta con backend local
- [ ] .env.local configurado para producción
- [ ] Deploy a Vercel exitoso
- [ ] Frontend accesible en URL pública
- [ ] Conecta con backend en producción

### Testing
- [ ] Búsqueda de medicamentos funciona
- [ ] Búsqueda de farmacias funciona
- [ ] Conversación multi-turn funciona
- [ ] Guardrails rechazan recomendaciones
- [ ] UI muestra mensajes correctamente
- [ ] Errores se manejan gracefully

### Documentación
- [ ] README actualizado con URLs
- [ ] Guía de setup
- [ ] Troubleshooting documentado
- [ ] Variables de entorno listadas

---

## 🎓 Tips para Trabajo Solo

### Organización

1. **Commits frecuentes**
   ```bash
   # Cada feature pequeña
   git add .
   git commit -m "feat: implementar X"
   ```

2. **Branches por día**
   ```bash
   git checkout -b day1-rag-setup
   git checkout -b day2-agent-simple
   # etc
   ```

3. **Testing después de cada cambio**
   ```bash
   # No acumular cambios sin probar
   # Probar inmediatamente
   ```

### Debugging

1. **Logging abundante**
   ```python
   logger.info(f"RAG search for: {query}")
   logger.debug(f"Results: {results}")
   ```

2. **Print statements** (está bien en desarrollo)
   ```python
   print(f"Agent response: {response}")
   ```

3. **Browser DevTools**
   ```
   Network tab para API calls
   Console para errores
   ```

### Productividad

1. **Timeboxing**
   ```
   Task: Setup Qdrant
   Time: 30 min
   Si pasa de 30 min, pedir ayuda o buscar alternativa
   ```

2. **Breaks**
   ```
   Cada 2 horas: 15 min break
   Evita burnout
   ```

3. **Priorización brutal**
   ```
   ¿Esto es necesario para el MVP?
   No → Déjalo para v2
   Sí → Hazlo ahora
   ```

---

## 📞 Recursos de Ayuda

### Documentación
- **Qdrant:** https://qdrant.tech/documentation/
- **LangChain:** https://python.langchain.com/docs/
- **FastAPI:** https://fastapi.tiangolo.com
- **Fly.io:** https://fly.io/docs
- **Vercel:** https://vercel.com/docs

### IA Assistants
- **Claude Code:** Para implementación rápida
- **ChatGPT:** Para dudas puntuales
- **GitHub Copilot:** Para sugerencias de código

### Stack Overflow
- Buscar errores específicos
- Revisar issues de GitHub de las librerías

---

## 🎉 Resultado Final Esperado

Después de 5-7 días tendrás:

✅ **Chatbot funcional** que responde preguntas sobre medicamentos y farmacias
✅ **RAG con Qdrant** buscando en ~1000 medicamentos
✅ **API MINSAL** integrada para farmacias de turno
✅ **Frontend moderno** en Next.js
✅ **Deployado en producción** (Fly.io + Vercel)
✅ **Documentado** para uso y mantenimiento
✅ **Estable** para demos y uso real

**URLs de producción:**
- Frontend: `https://tu-app.vercel.app`
- Backend: `https://tu-app.fly.dev`
- API Docs: `https://tu-app.fly.dev/docs`

---

## 🚀 Siguiente Paso INMEDIATO

**AHORA MISMO:**

1. **Clonar template de trabajo:**
   ```bash
   git checkout develop
   git checkout -b solo-deploy
   ```

2. **Leer día 1 completo:**
   ```bash
   # Entender qué harás hoy
   # Preparar mentalmente
   ```

3. **Empezar Día 1:**
   ```bash
   # Setup Qdrant Cloud
   # Cargar datos
   # Testing RAG
   ```

**GO! 🚀**

Empieza con el Día 1 y avanza paso a paso. Cada día tiene un entregable claro.

¿Necesitas que te ayude con algún día específico o empezamos con el Día 1 ahora mismo?
