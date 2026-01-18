# Deployment Guide - ChatBot Médico

Esta guía cubre el deployment del backend (Fly.io) y frontend (Vercel).

## 📋 Pre-requisitos

### Cuentas Necesarias

1. **Fly.io** (Backend)
   - Crear cuenta en https://fly.io
   - Instalar CLI: `curl -L https://fly.io/install.sh | sh`
   - Login: `fly auth login`

2. **Vercel** (Frontend)
   - Crear cuenta en https://vercel.com
   - Instalar CLI: `npm install -g vercel`
   - Login: `vercel login`

3. **Qdrant Cloud** (Vector Store - opcional para desarrollo)
   - https://cloud.qdrant.io

4. **OpenAI API**
   - API key desde https://platform.openai.com

## 🗄️ Setup PostgreSQL en Fly.io

El backend necesita PostgreSQL para el checkpointer de LangGraph.

```bash
# Crear base de datos PostgreSQL en Fly.io
fly postgres create --name chatbot-medico-db --region scl

# Esto te dará una connection string como:
# postgres://username:password@hostname:5432/dbname

# Guardar esta información - la necesitarás para los secrets
```

## 🚀 Deploy Backend (Fly.io)

### 1. Preparar el proyecto

```bash
cd deployment

# Editar fly.toml si necesitas cambiar configuración
# Región por defecto: scl (Santiago, Chile)
```

### 2. Configurar Secrets

```bash
# Configurar todas las variables de entorno como secrets
fly secrets set \
  OPENAI_API_KEY=sk-your-key-here \
  POSTGRES_USER=your_db_user \
  POSTGRES_PASSWORD=your_db_password \
  POSTGRES_HOST=your-db.internal \
  POSTGRES_DB=chatbot_medico \
  QDRANT_URL=https://your-qdrant.io \
  QDRANT_API_KEY=your-qdrant-key

# Verificar secrets configurados
fly secrets list
```

### 3. Launch & Deploy

```bash
# Primera vez - crear app
fly launch --config fly.toml

# O si ya existe, solo deploy
fly deploy

# Ver logs
fly logs

# Verificar status
fly status

# Abrir app en el browser
fly open
```

### 4. Verificar Deployment

```bash
# Health check
curl https://your-app.fly.dev/api/v1/health

# O visitar la documentación
# https://your-app.fly.dev/docs
```

### Troubleshooting Backend

```bash
# Ver logs en tiempo real
fly logs -a chatbot-medico-api

# SSH al contenedor
fly ssh console

# Ver configuración
fly config show

# Restart app
fly apps restart chatbot-medico-api
```

## 🎨 Deploy Frontend (Vercel)

### Opción 1: Deploy desde Git (Recomendado)

1. **Push tu código a GitHub**
   ```bash
   cd proyecto-final
   git init
   git add .
   git commit -m "Initial commit"
   git remote add origin https://github.com/tu-usuario/chatbot-medico.git
   git push -u origin main
   ```

2. **Conectar en Vercel Dashboard**
   - Ir a https://vercel.com/new
   - Seleccionar tu repositorio
   - Framework Preset: **Next.js**
   - Root Directory: `frontend`
   - Build Command: `npm run build` (auto-detectado)
   - Output Directory: `.next` (auto-detectado)

3. **Configurar Environment Variables**
   En Vercel dashboard → Settings → Environment Variables:
   ```
   NEXT_PUBLIC_API_URL=https://your-backend.fly.dev/api/v1
   ```

4. **Deploy**
   - Click "Deploy"
   - Vercel automáticamente construirá y desplegará
   - Deploy automático en cada push a main

### Opción 2: Deploy con CLI

```bash
cd frontend

# Primera vez
vercel

# Seguir el wizard:
# - Set up and deploy? Yes
# - Which scope? (tu cuenta)
# - Link to existing project? No
# - Project name? chatbot-medico-frontend
# - Directory? ./
# - Override settings? No

# Configurar environment variable
vercel env add NEXT_PUBLIC_API_URL

# Production deploy
vercel --prod
```

### 4. Verificar Deployment

Visita tu URL de Vercel (ej: `https://chatbot-medico.vercel.app`)

### Troubleshooting Frontend

```bash
# Ver logs
vercel logs

# Ver información del proyecto
vercel inspect

# Redeploy
vercel --prod --force
```

## 🔗 Conectar Frontend y Backend

Después del deployment:

1. **Actualizar CORS en Backend**

   Agregar tu dominio de Vercel a la lista de orígenes permitidos:

   ```bash
   # En Fly.io
   fly secrets set BACKEND_CORS_ORIGINS="https://your-app.vercel.app,http://localhost:3000"
   ```

2. **Verificar Conexión**

   Abrir tu frontend y enviar un mensaje de prueba.

## 🐳 Deploy Local con Docker Compose

Para desarrollo o testing local del stack completo:

```bash
cd deployment

# Crear .env con las variables necesarias
cat > .env << EOF
OPENAI_API_KEY=sk-your-key
QDRANT_URL=https://your-qdrant
QDRANT_API_KEY=your-key
EOF

# Levantar servicios
docker-compose up -d

# Ver logs
docker-compose logs -f

# Detener
docker-compose down

# Limpiar todo (incluyendo volúmenes)
docker-compose down -v
```

Servicios disponibles:
- Backend: http://localhost:8000
- PostgreSQL: localhost:5432

## 📊 Monitoring

### Fly.io

```bash
# Métricas
fly dashboard metrics

# Logs
fly logs --app chatbot-medico-api

# Status
fly status
```

### Vercel

- Dashboard: https://vercel.com/dashboard
- Analytics automático incluido
- Real-time logs en el dashboard

## 🔒 Security Checklist

Antes de producción:

- [ ] Cambiar todas las passwords por defecto
- [ ] Usar secrets para API keys (no hardcodear)
- [ ] Habilitar HTTPS (automático en Fly.io y Vercel)
- [ ] Configurar CORS correctamente
- [ ] Implementar rate limiting
- [ ] Agregar authentication si es necesario
- [ ] Revisar permisos de PostgreSQL
- [ ] Habilitar monitoring y alertas

## 💰 Costos Estimados

### Fly.io (Backend)
- **Free Tier**: 3 VMs compartidas (suficiente para desarrollo)
- **Hobby Plan**: ~$5-10/mes para producción
- **PostgreSQL**: ~$2-5/mes (1GB storage)

### Vercel (Frontend)
- **Hobby (Free)**: Incluye 100GB bandwidth
- **Pro**: $20/mes si necesitas más

### Servicios Externos
- **OpenAI API**: Pay-as-you-go (~$0.002 per 1K tokens GPT-4o)
- **Qdrant Cloud**: Free tier 1GB, luego ~$25/mes

**Total estimado desarrollo**: $0-10/mes
**Total estimado producción**: $30-50/mes

## 🔄 CI/CD

### GitHub Actions (Opcional)

Crear `.github/workflows/deploy.yml`:

```yaml
name: Deploy

on:
  push:
    branches: [main]

jobs:
  deploy-backend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: superfly/flyctl-actions/setup-flyctl@master
      - run: flyctl deploy --remote-only
        env:
          FLY_API_TOKEN: ${{ secrets.FLY_API_TOKEN }}

  deploy-frontend:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: amondnet/vercel-action@v20
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.ORG_ID }}
          vercel-project-id: ${{ secrets.PROJECT_ID }}
```

## 📱 Dominios Custom (Opcional)

### Backend (Fly.io)
```bash
fly certs add your-domain.com
fly certs show your-domain.com
```

### Frontend (Vercel)
En Vercel Dashboard → Settings → Domains → Add Domain

## 🆘 Support

- **Fly.io**: https://community.fly.io
- **Vercel**: https://vercel.com/support
- **Next.js**: https://nextjs.org/docs
