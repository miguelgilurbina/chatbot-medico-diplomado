# Quick Start Guide - ChatBot Médico

Guía rápida para poner en marcha el proyecto en 10 minutos.

## ⚡ Setup Rápido (Desarrollo Local)

### 1. Backend (5 minutos)

```bash
# 1. Navegar al backend
cd backend

# 2. Crear ambiente virtual
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
copy .env.example .env

# Editar .env y agregar tu OPENAI_API_KEY:
# OPENAI_API_KEY=sk-tu-key-aqui

# 5. Ejecutar servidor
uvicorn app.main:app --reload

# ✅ Backend corriendo en http://localhost:8000
# ✅ Documentación en http://localhost:8000/docs
```

### 2. Frontend (5 minutos)

```bash
# En otra terminal

# 1. Navegar al frontend
cd frontend

# 2. Instalar dependencias
npm install

# 3. Configurar variables de entorno
copy .env.local.example .env.local

# El .env.local ya tiene la configuración correcta:
# NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1

# 4. Ejecutar servidor de desarrollo
npm run dev

# ✅ Frontend corriendo en http://localhost:3000
```

### 3. Probar el Sistema

Abre http://localhost:3000 en tu browser y prueba:

1. **Pregunta sobre farmacias:**
   ```
   ¿Qué farmacias están de turno en Providencia?
   ```

2. **Pregunta sobre medicamento:**
   ```
   ¿Qué es la aspirina?
   ```

3. **Intento de recomendación (debe rechazar):**
   ```
   ¿Qué debería tomar para el dolor de cabeza?
   ```

## 🐳 Alternativa con Docker

Si prefieres usar Docker:

```bash
cd deployment

# Configurar environment variables
export OPENAI_API_KEY=sk-tu-key-aqui

# Levantar todo el stack
docker-compose up -d

# Ver logs
docker-compose logs -f backend

# ✅ Backend: http://localhost:8000
# ✅ PostgreSQL: localhost:5432

# Detener
docker-compose down
```

**Nota:** El frontend NO está en docker-compose. Corre `npm run dev` separadamente.

## 🧪 Verificar que Todo Funciona

### Backend Health Check

```bash
curl http://localhost:8000/api/v1/health
```

Deberías ver:
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "environment": "development",
  ...
}
```

### Test Chat Endpoint

```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "test_user",
    "message": "Hola"
  }'
```

### Test Frontend

1. Abre http://localhost:3000
2. Deberías ver el chat interface
3. Escribe un mensaje y envía
4. Deberías recibir una respuesta del bot

## 🚨 Troubleshooting

### Error: "ModuleNotFoundError"
```bash
# Asegúrate de estar en el ambiente virtual
cd backend
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Error: "Address already in use" (Puerto 8000)
```bash
# Matar proceso en puerto 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Mac/Linux:
lsof -ti:8000 | xargs kill -9
```

### Frontend no se conecta al backend
1. Verificar que backend esté corriendo (http://localhost:8000/docs)
2. Verificar CORS en backend/.env
3. Verificar NEXT_PUBLIC_API_URL en frontend/.env.local

### Error de CORS
Agregar en `backend/.env`:
```env
BACKEND_CORS_ORIGINS=["http://localhost:3000"]
```

## 📝 Estado Actual del Proyecto

### ✅ Lo que YA funciona:

- **Backend FastAPI** completamente funcional
- **Todos los endpoints** implementados y documentados
- **Frontend Next.js** con interfaz de chat
- **Mocks** para desarrollo independiente:
  - Servicio de agente conversacional (mock)
  - Cliente MINSAL con datos de ejemplo
  - Servicio RAG con medicamentos comunes

### ⏳ Lo que FALTA (para integración):

- **LangGraph Agent** (Persona 1)
- **RAG con Qdrant** (Persona 2)
- **PostgreSQL Checkpointer** (tú + Persona 1)
- **Deploy a producción** (siguiente paso)

## 🎯 Próximos Pasos

1. **Desarrollo Independiente** (ahora):
   - Sigue trabajando con los mocks
   - Mejora el frontend
   - Familiarízate con la estructura

2. **Integración** (cuando tus compañeros terminen):
   - Reemplazar mocks por implementaciones reales
   - Testing end-to-end
   - Ver `docs/TODO.md` para detalles

3. **Deployment** (al final):
   - Ver `docs/DEPLOYMENT.md`
   - Deploy backend a Fly.io
   - Deploy frontend a Vercel

## 📚 Documentación Completa

- **README.md** - Overview del proyecto
- **docs/API.md** - Documentación de endpoints
- **docs/DEPLOYMENT.md** - Guía de deployment
- **docs/TODO.md** - Lista de tareas pendientes

## 💡 Tips

1. **Desarrollo en paralelo**: Los mocks te permiten trabajar mientras tus compañeros terminan sus partes

2. **Testing**: Usa http://localhost:8000/docs para probar endpoints directamente

3. **Hot reload**: Tanto backend como frontend tienen auto-reload activado

4. **Debugging**:
   - Backend: Los logs aparecen en la consola donde corriste uvicorn
   - Frontend: Abre DevTools en el browser (F12)

5. **Git**: Haz commits frecuentes de tu progreso

## 🆘 Need Help?

- Ver `docs/TODO.md` para tareas específicas
- Revisar ejemplos en `docs/API.md`
- Consultar con tus compañeros de equipo
