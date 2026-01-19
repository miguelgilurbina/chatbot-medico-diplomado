# Guía de Contribución - ChatBot Médico

¡Gracias por contribuir al proyecto! 🎉

## 🚀 Inicio Rápido

1. **Clona el repositorio**
   ```bash
   git clone https://github.com/miguelgilurbina/chatbot-medico-diplomado.git
   cd chatbot-medico-diplomado
   ```

2. **Cambia a develop**
   ```bash
   git checkout develop
   git pull origin develop
   ```

3. **Lee la documentación**
   - `EMPEZAR_AQUI.md` - Guía de inicio
   - `docs/GITFLOW_GUIDE.md` - Workflow de Git
   - `docs/PLAN_DE_ACCION.md` - Plan del proyecto

## 🌳 GitFlow

Usamos GitFlow para organizar el desarrollo. **Lee `docs/GITFLOW_GUIDE.md` para detalles completos.**

### Ramas Principales

- `main` - Código en producción (protegida)
- `develop` - Integración de features (protegida)

### Ramas de Trabajo

- `feature/*` - Nuevas funcionalidades
- `bugfix/*` - Corrección de bugs
- `hotfix/*` - Arreglos urgentes

### Workflow Básico

```bash
# 1. Actualizar develop
git checkout develop
git pull origin develop

# 2. Crear feature branch
git checkout -b feature/mi-feature

# 3. Hacer cambios y commits
git add .
git commit -m "feat: descripción"

# 4. Push
git push -u origin feature/mi-feature

# 5. Crear PR
gh pr create --base develop --title "Feature: Mi Feature"
```

## 📝 Convenciones de Commits

Usamos **Conventional Commits**:

```
tipo: descripción corta

- Detalle 1
- Detalle 2
```

**Tipos:**
- `feat:` - Nueva funcionalidad
- `fix:` - Corrección de bug
- `docs:` - Documentación
- `style:` - Formato (no afecta lógica)
- `refactor:` - Refactorización
- `test:` - Tests
- `chore:` - Mantenimiento

**Ejemplos:**
```bash
git commit -m "feat: implementar nodo classifier"
git commit -m "fix: corregir error en RAG search"
git commit -m "docs: actualizar guía de setup"
```

## 🔍 Code Review

Todos los cambios requieren PR y review:

1. Crear PR hacia `develop`
2. Esperar review de al menos 1 compañero
3. Atender comentarios si los hay
4. Mergear cuando esté aprobado

## 🧪 Testing

Antes de crear PR:

```bash
# Backend
cd backend
pytest

# Frontend
cd frontend
npm test
```

## 📚 Documentación

Si tus cambios afectan:
- **API:** Actualizar `docs/API.md`
- **Setup:** Actualizar `QUICKSTART.md`
- **Arquitectura:** Actualizar documentación relevante

## 🚫 No Hacer

- ❌ NO commitear directo a `main` o `develop`
- ❌ NO hacer force push
- ❌ NO commitear archivos sensibles (.env, etc)
- ❌ NO crear ramas sin prefijo (feature/, bugfix/, etc)

## 🆘 ¿Necesitas Ayuda?

- **GitFlow:** `docs/GITFLOW_GUIDE.md`
- **Setup:** `QUICKSTART.md`
- **Plan:** `docs/PLAN_DE_ACCION.md`
- **Issues:** Crea un issue en GitHub
- **Equipo:** Canal de Slack/WhatsApp

## 🎓 Herramientas IA

Si usas Claude Code, Cursor, Copilot, etc:

**Lee:** `docs/GITFLOW_GUIDE.md` sección "Guía para Herramientas IA"

---

¡Gracias por contribuir! 🚀
