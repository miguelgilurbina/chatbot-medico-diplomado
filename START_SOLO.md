# 🚀 START - Deploy Solo

**Objetivo:** Proyecto desplegado en 5-7 días
**Plan completo:** `docs/TODO_SOLO.md`

---

## ⚡ Quick Start

### Paso 1: Lee el Plan
```bash
cat docs/TODO_SOLO.md
```

### Paso 2: Crea Branch de Trabajo
```bash
git checkout develop
git checkout -b solo-deploy
```

### Paso 3: Empieza Día 1

---

## 📅 Timeline

| Día | Objetivo | Tiempo |
|-----|----------|--------|
| **1** | 🔴 RAG funcionando | 6-8h |
| **2** | 🔴 Agent simple | 6-8h |
| **3** | 🔴 Sistema local completo | 6-8h |
| **4** | 🟡 Backend en Fly.io | 6-8h |
| **5** | 🟡 Frontend en Vercel | 6-8h |
| **6** | 🟢 Mejoras y estabilidad | 6-8h |
| **7** | 🟢 Docs y entrega | 6-8h |

**MVP en 5 días:** Días 1-5 = Proyecto funcional en producción

---

## 🎯 DÍA 1 - HOY

### Morning Session (3-4h)

**1. Setup Qdrant Cloud (30 min)**
- [ ] Ir a https://cloud.qdrant.io
- [ ] Crear cuenta
- [ ] Crear cluster
- [ ] Copiar URL y API key

**2. Configurar .env (15 min)**
```bash
cd backend
cp .env.example .env
# Editar .env:
# OPENAI_API_KEY=sk-...
# QDRANT_URL=https://...
# QDRANT_API_KEY=...
```

**3. Cargar datos (1h)**
```bash
cd backend
pip install -r requirements.txt
python scripts/prepare_qdrant.py
```

**4. Testing RAG (1h)**
```bash
# Crear test simple
python -c "
from app.services.rag_service import rag_service
import asyncio

async def test():
    results = await rag_service.search_medicines('ibuprofeno', limit=3)
    print(results)

asyncio.run(test())
"
```

### Afternoon Session (3-4h)

**5. Verificar RAG Service (1h)**
```bash
# Levantar backend
uvicorn app.main:app --reload

# En otra terminal, probar endpoint:
curl "http://localhost:8000/api/v1/medicines/search?q=ibuprofeno&limit=3"
```

**6. Health Check (30min)**
```python
# Agregar endpoint en backend/app/api/routes/health.py
@router.get("/rag")
async def rag_health():
    # Verificar Qdrant
    # Retornar status
```

**7. Commit progreso (15min)**
```bash
git add .
git commit -m "feat(day1): setup Qdrant y RAG funcionando

- Qdrant Cloud configurado
- Datos cargados (~1000 docs)
- RAG service verificado
- Health check agregado"
git push -u origin solo-deploy
```

---

## ✅ Al Final del Día 1

Deberías tener:
- ✅ Qdrant Cloud con datos
- ✅ RAG service funcionando (no en mock)
- ✅ Endpoint /medicines/search retornando resultados reales
- ✅ Health check pasando
- ✅ Código commiteado

---

## 🆘 Troubleshooting Día 1

### "prepare_qdrant.py falla"
```bash
# Verificar .env
cat backend/.env | grep QDRANT

# Verificar conexión
ping tu-cluster.qdrant.io

# Ver logs detallados
python scripts/prepare_qdrant.py 2>&1 | tee qdrant_setup.log
```

### "RAG retorna mock data"
```python
# Verificar en rag_service.py
print(f"Mock mode: {self.mock_mode}")
# Debe ser False

# Verificar import
from app.rag.rag_modulo3 import build_rag_components
```

### "OpenAI API key invalid"
```bash
# Verificar key
echo $OPENAI_API_KEY

# Probar key
curl https://api.openai.com/v1/models \
  -H "Authorization: Bearer $OPENAI_API_KEY"
```

---

## 📞 Recursos

**Plan completo:** `docs/TODO_SOLO.md`
**Guía RAG:** `docs/GUIA_INTEGRACION_COMPAÑERO.md`
**Qdrant Docs:** https://qdrant.tech/documentation/

---

## 🚀 Después de Día 1

```bash
# Ver día 2
cat docs/TODO_SOLO.md | grep -A 50 "DÍA 2"
```

**Día 2 = Agent simple implementado**

---

**¡Empieza ahora!** ⚡

El día 1 es crítico. Todo lo demás depende de tener el RAG funcionando.

Tómate tu tiempo, verifica cada paso, y commitea progreso.
