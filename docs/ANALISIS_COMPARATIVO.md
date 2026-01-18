# Análisis Comparativo - Proyectos de Farmacia

**Fecha:** 2026-01-18

---

## 📊 Resumen Ejecutivo

Ambos proyectos son chatbots de farmacias con RAG, pero con diferentes enfoques arquitectónicos. El proyecto del compañero tiene **componentes ya implementados** que pueden acelerar significativamente el desarrollo de tu solución.

---

## 🔍 Comparación de Arquitecturas

### Tu Proyecto (Actual)

```
Frontend (Next.js) → FastAPI + LangGraph → PostgreSQL Checkpointing
                           ↓
                    Services (mocks):
                    - MINSAL API
                    - RAG (Qdrant)
                    - Agent Service
```

**Estado:**
- ✅ Estructura completa
- ⏳ LangGraph sin implementar
- ⏳ RAG sin conectar
- ✅ Mocks funcionando

### Proyecto del Compañero

```
Frontend (HTML + Geoloc) → FastAPI + Swarm Agents → PostgreSQL/Neon
                                  ↓
                           Qdrant (funcional):
                           - DrugData.csv
                           - Embeddings OpenAI
```

**Estado:**
- ✅ RAG completamente funcional
- ✅ Multi-agent system implementado
- ✅ Persistencia de usuarios
- ✅ Geolocalización activa

---

## 🎯 Elementos Clave que Puedes Reutilizar

### 1. **Módulo RAG Completo** ⭐⭐⭐

**Ubicación:** `src/rag_modulo3/`

**Qué incluye:**
- ✅ Configuración de Qdrant
- ✅ Preparación de datos (CSV → embeddings)
- ✅ Prompts optimizados
- ✅ Chain de búsqueda semántica

**Impacto en tu proyecto:**
- Reemplaza completamente `backend/app/services/rag_service.py` (mock)
- Acelera el trabajo de "Persona 2"
- Provee dataset real de medicamentos

**Cómo integrarlo:**
```python
# Tu archivo actual: backend/app/services/rag_service.py (mock)
# Reemplazar con: src/rag_modulo3/ del compañero

# Adaptar:
- Configuración de Qdrant
- Funciones de búsqueda
- Formateo de respuestas
```

---

### 2. **Script de Preparación de Datos** ⭐⭐⭐

**Ubicación:** `scripts/rag_data_preparation.py`

**Qué hace:**
- Carga `DrugData.csv` (base de datos de medicamentos)
- Genera embeddings con OpenAI
- Carga datos a Qdrant Cloud
- Configura colecciones e índices

**Impacto en tu proyecto:**
- **Crítico para Persona 2**: Necesita esto para poblar Qdrant
- Ahorra ~4-6 horas de desarrollo
- Provee estructura probada

**Cómo usarlo:**
```bash
# 1. Copiar script a tu proyecto
cp scripts/rag_data_preparation.py backend/scripts/

# 2. Copiar dataset
cp excel/DrugData.csv backend/data/

# 3. Ejecutar
cd backend
python scripts/rag_data_preparation.py
```

---

### 3. **Dataset de Medicamentos** ⭐⭐⭐

**Ubicación:** `excel/DrugData.csv`

**Contenido:**
- Nombres de medicamentos
- Precios
- Atributos (presentación, laboratorio, etc.)
- Información para retrieval

**Impacto en tu proyecto:**
- Dataset listo para usar
- No necesitas buscar/crear vademécum
- Compatible con Qdrant

---

### 4. **Sistema Multi-Agente (Swarm)** ⭐⭐

**Ubicación:** `app/rag_farmacias_medicamentos.py`

**Arquitectura:**
```python
# 3 agentes especializados:
1. auxiliar_agente (recepcionista)
   - Saludos
   - Búsqueda de farmacias

2. farmaceutico_agente
   - Información de medicamentos
   - Consultas de RAG

3. doctor_agente
   - Educación en salud
   - Guardrails (NO recomendaciones)
```

**Impacto en tu proyecto:**
- **Inspiración para LangGraph** (Persona 1)
- Estructura de routing ya probada
- Lógica de guardrails implementada

**Diferencias con LangGraph:**
- Usa OpenAI Swarm (más simple)
- Tu proyecto usa LangGraph (más robusto)
- Concepto similar: routing condicional

**Cómo adaptarlo:**
```python
# NO copiar directamente (diferentes frameworks)
# USAR como referencia para:
- Definir nodos en LangGraph
- Lógica de routing
- Guardrails de seguridad
```

---

### 5. **Persistencia de Usuarios** ⭐⭐

**Ubicación:** `app/rag_farmacias_medicamentos.py` (funciones de DB)

**Qué hace:**
- Tracking por número de teléfono
- Almacena consultas de medicamentos
- Historial de temas de salud

**Impacto en tu proyecto:**
- **Feature adicional** no contemplada originalmente
- Complementa el checkpointing de LangGraph
- Analytics de uso

**Cómo integrarlo:**
```python
# Agregar a: backend/app/services/user_service.py (nuevo)
# Funciones:
- save_user_query()
- get_user_history()
- track_medicine_queries()
```

---

### 6. **Geolocalización en Frontend** ⭐

**Ubicación:** `static/geoloc.html`

**Qué hace:**
- Browser-based geolocation API
- Busca farmacias cercanas
- Integración con API de farmacias

**Impacto en tu proyecto:**
- Mejora UX del frontend
- Feature diferenciador

**Cómo integrarlo:**
```typescript
// Agregar a: frontend/components/PharmacyLocator.tsx (nuevo)
// Usar Geolocation API
// Enviar coords a backend
```

---

## 🔄 Plan de Integración Recomendado

### Fase 1: RAG y Datos (URGENTE - Persona 2)

**Tiempo estimado:** 1 día

**Pasos:**
1. Copiar `DrugData.csv` a `backend/data/`
2. Copiar `scripts/rag_data_preparation.py` a `backend/scripts/`
3. Copiar módulo `src/rag_modulo3/` a `backend/app/rag/`
4. Ejecutar script de carga de datos
5. Actualizar `backend/app/services/rag_service.py` para usar módulo real

**Archivos a modificar:**
```
backend/
├── data/
│   └── DrugData.csv                    ← COPIAR
├── scripts/
│   └── rag_data_preparation.py         ← COPIAR
├── app/
│   ├── rag/                            ← COPIAR módulo completo
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── data_prep.py
│   │   ├── prompts.py
│   │   └── chain.py
│   └── services/
│       └── rag_service.py              ← ACTUALIZAR (quitar mock)
```

---

### Fase 2: LangGraph con Referencia Swarm (Persona 1)

**Tiempo estimado:** 2-3 días

**Pasos:**
1. Estudiar `app/rag_farmacias_medicamentos.py` del compañero
2. Identificar lógica de routing de agentes
3. Implementar nodos equivalentes en LangGraph
4. Integrar guardrails de seguridad

**Estructura de nodos:**
```python
# backend/app/services/langgraph_agent.py

# Inspirado en swarm del compañero:
Nodo 1: classifier
  → Determina intención (saludo, farmacia, medicamento, salud)

Nodo 2: pharmacy_search
  → Llama tool de farmacias

Nodo 3: medicine_search
  → Llama RAG service

Nodo 4: health_education
  → Respuestas generales con guardrails

Nodo 5: responder
  → Genera respuesta final
```

---

### Fase 3: Features Adicionales (Opcional)

**Prioridad baja, pero valiosas:**

1. **Persistencia de usuarios**
   - Crear `backend/app/services/user_service.py`
   - Tablas en PostgreSQL
   - Tracking de consultas

2. **Geolocalización**
   - Crear `frontend/components/PharmacyLocator.tsx`
   - Integrar con browser geolocation
   - UI para farmacias cercanas

3. **Notebook de exploración**
   - Copiar `notebooks/rag_exploration_data.ipynb`
   - Para testing y debugging de RAG

---

## 📦 Archivos Específicos a Copiar

### Copiar Directamente (Sin cambios)

```bash
# Dataset
cp ../proyecto_compañero/excel/DrugData.csv ./backend/data/

# Data de farmacias
cp ../proyecto_compañero/data/*.json ./backend/data/

# Notebook (opcional)
cp ../proyecto_compañero/notebooks/rag_exploration_data.ipynb ./backend/notebooks/
```

### Copiar y Adaptar (Requiere modificaciones)

```bash
# Script de preparación
cp ../proyecto_compañero/scripts/rag_data_preparation.py ./backend/scripts/
# MODIFICAR: rutas de archivos, configuración Qdrant

# Módulo RAG
cp -r ../proyecto_compañero/src/rag_modulo3 ./backend/app/rag
# MODIFICAR: imports, integración con tu estructura
```

### Usar como Referencia (NO copiar)

```bash
# Sistema de agentes (diferente framework)
./app/rag_farmacias_medicamentos.py
# LEER para entender lógica, REIMPLEMENTAR en LangGraph

# Frontend
./static/geoloc.html
# LEER para entender geolocation, REIMPLEMENTAR en React
```

---

## ⚠️ Diferencias Importantes a Considerar

### 1. Framework de Agentes

| Aspecto | Tu Proyecto | Compañero |
|---------|-------------|-----------|
| Framework | **LangGraph** | OpenAI Swarm |
| Complejidad | Mayor (más features) | Menor (más simple) |
| Checkpointing | PostgreSQL nativo | Custom DB |
| State Management | Automático | Manual |

**Recomendación:** NO reemplazar LangGraph con Swarm. Usar Swarm como **referencia conceptual**.

---

### 2. Frontend

| Aspecto | Tu Proyecto | Compañero |
|---------|-------------|-----------|
| Framework | **Next.js + React** | HTML estático |
| Styling | Tailwind CSS | CSS vanilla |
| Features | Chat conversacional | Chat + Geolocalización |

**Recomendación:** Mantener Next.js, agregar geolocalización como componente adicional.

---

### 3. Persistencia

| Aspecto | Tu Proyecto | Compañero |
|---------|-------------|-----------|
| Propósito | Checkpointing LangGraph | User tracking |
| Base de datos | PostgreSQL | PostgreSQL/Neon |
| Alcance | Conversación | Usuarios + Conversación |

**Recomendación:** Combinar ambos enfoques (checkpointing + user tracking).

---

## 🎯 Quick Wins Inmediatos

### Hoy puedes hacer:

1. **Copiar DrugData.csv** (5 min)
   ```bash
   # Si tienes acceso al repo
   git clone https://github.com/fsalfate1/proyecto_final_diplomado_compartir
   cp proyecto_final_diplomado_compartir/excel/DrugData.csv ./backend/data/
   ```

2. **Copiar script de preparación** (10 min)
   ```bash
   cp proyecto_final_diplomado_compartir/scripts/rag_data_preparation.py ./backend/scripts/
   ```

3. **Estudiar módulo RAG** (30 min)
   ```bash
   # Leer archivos clave:
   cat proyecto_final_diplomado_compartir/src/rag_modulo3/config.py
   cat proyecto_final_diplomado_compartir/src/rag_modulo3/chain.py
   ```

4. **Compartir con Persona 2** (5 min)
   - Enviarle link a DrugData.csv
   - Explicar que ya existe script de carga
   - Pueden acelerar su trabajo

---

## 📈 Impacto en Timeline

### Antes (Timeline original)
```
Semana 1: Desarrollo independiente
Semana 2: Integración
Semana 3: Testing
Semana 4: Deployment
```

### Después (Con componentes del compañero)
```
Semana 1: Desarrollo acelerado ← 50% más rápido
  - RAG funcional en 1 día vs 5 días
  - LangGraph con referencia clara

Semana 2: Testing y refinamiento
  - Más tiempo para testing
  - Features adicionales (geoloc, user tracking)

Semana 3: Deployment + docs
```

**Ahorro de tiempo:** ~1 semana completa

---

## 🔧 Tareas Concretas para el Equipo

### Para TI (Hoy)

- [ ] Clonar repo del compañero
- [ ] Copiar DrugData.csv
- [ ] Copiar scripts de preparación
- [ ] Leer documentación de su módulo RAG
- [ ] Compartir hallazgos con equipo

### Para Persona 2 (Esta semana)

- [ ] Recibir DrugData.csv y scripts
- [ ] Ejecutar script de carga
- [ ] Adaptar módulo RAG a tu estructura
- [ ] Actualizar rag_service.py

### Para Persona 1 (Esta semana)

- [ ] Estudiar lógica de agentes del compañero
- [ ] Identificar nodos necesarios en LangGraph
- [ ] Diseñar routing condicional
- [ ] Implementar guardrails

---

## 🎓 Lecciones Aprendidas

### Del Proyecto del Compañero

✅ **Bien hecho:**
- RAG completamente funcional
- Dataset real de medicamentos
- Sistema multi-agente claro
- Geolocalización útil

⚠️ **Áreas de mejora:**
- Frontend muy básico (HTML estático)
- Falta documentación estructurada
- Deployment config incompleto
- Testing ausente

### Para Tu Proyecto

✅ **Ya tienes ventaja:**
- Documentación completa
- Frontend moderno (Next.js)
- Deployment preparado
- Estructura escalable

🔄 **Puedes mejorar con:**
- RAG del compañero (funcional)
- Dataset real (DrugData.csv)
- Ideas de features (geoloc, user tracking)

---

## 💡 Recomendaciones Finales

### Prioridad ALTA
1. ✅ Integrar módulo RAG del compañero
2. ✅ Usar DrugData.csv como dataset
3. ✅ Estudiar sistema de agentes como referencia

### Prioridad MEDIA
4. ⏳ Agregar user tracking
5. ⏳ Implementar geolocalización

### Prioridad BAJA
6. ⏳ Copiar notebook de exploración
7. ⏳ Estudiar optimizaciones

---

## 📞 Próximos Pasos

1. **HOY:**
   - Clonar repo del compañero
   - Revisar este análisis con el equipo
   - Decidir qué integrar

2. **Esta semana:**
   - Persona 2: Integrar RAG
   - Persona 1: Estudiar agentes
   - TÚ: Coordinar integración

3. **Próxima semana:**
   - Testing conjunto
   - Features adicionales
   - Preparar deployment

---

## 🔗 Enlaces Importantes

- **Repo compañero:** https://github.com/fsalfate1/proyecto_final_diplomado_compartir
- **Tu docs:** `docs/INTEGRATION.md`, `docs/TODO.md`
- **LangGraph docs:** https://langchain-ai.github.io/langgraph/

---

**Conclusión:** El proyecto del compañero tiene componentes **muy valiosos** que pueden acelerar significativamente tu desarrollo, especialmente el módulo RAG y el dataset. La arquitectura de agentes puede servir de referencia para implementar LangGraph. Recomiendo integración inmediata del RAG.
