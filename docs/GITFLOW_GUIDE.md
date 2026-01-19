# Guía de GitFlow - ChatBot Médico
**Fecha:** 2026-01-18
**Para:** Desarrollo con Claude Code, Cursor, Codex y otras herramientas IA

---

## 🌳 Estructura de Ramas

Usamos **GitFlow** para organizar el desarrollo:

```
main (producción)
  │
  ├── develop (desarrollo)
  │     │
  │     ├── feature/nombre-feature (nuevas funcionalidades)
  │     ├── bugfix/nombre-bug (corrección de bugs)
  │     └── hotfix/nombre-hotfix (arreglos urgentes)
  │
  └── release/vX.X.X (preparación de releases)
```

### Descripción de Ramas

| Rama | Propósito | Protegida | Base |
|------|-----------|-----------|------|
| `main` | Código en producción | ✅ Sí | - |
| `develop` | Integración de features | ✅ Sí | `main` |
| `feature/*` | Nuevas funcionalidades | ❌ No | `develop` |
| `bugfix/*` | Corrección de bugs | ❌ No | `develop` |
| `hotfix/*` | Arreglos urgentes | ❌ No | `main` |
| `release/*` | Preparación de versión | ❌ No | `develop` |

---

## 🚀 Workflow Básico

### 1. Clonar el Repositorio (Primera vez)

```bash
# Clonar
git clone https://github.com/miguelgilurbina/chatbot-medico-diplomado.git
cd chatbot-medico-diplomado

# Verificar ramas
git branch -a
# Deberías ver: main, develop

# Cambiarte a develop
git checkout develop
git pull origin develop
```

### 2. Trabajar en una Nueva Feature

```bash
# Asegurarte de estar en develop actualizado
git checkout develop
git pull origin develop

# Crear rama de feature
git checkout -b feature/nombre-de-tu-feature

# Ejemplo: feature/langgraph-agent
# Ejemplo: feature/qdrant-setup
# Ejemplo: feature/langchain-tools
```

### 3. Hacer Commits

```bash
# Hacer cambios en tu código...

# Ver estado
git status

# Agregar archivos
git add .

# Commit con mensaje descriptivo
git commit -m "feat: implementar nodo classifier en LangGraph

- Agregar función classifier_node
- Definir lógica de routing por intención
- Tests unitarios del nodo

Co-Authored-By: Claude Code <noreply@anthropic.com>"

# Push a tu rama
git push -u origin feature/nombre-de-tu-feature
```

### 4. Crear Pull Request

```bash
# Opción 1: Usar GitHub CLI
gh pr create --base develop --title "Feature: Nombre de tu feature" --body "Descripción detallada"

# Opción 2: Ir a GitHub
# https://github.com/miguelgilurbina/chatbot-medico-diplomado/pulls
# Click en "New Pull Request"
# Base: develop <- Compare: feature/tu-feature
```

### 5. Después del Merge

```bash
# Volver a develop
git checkout develop
git pull origin develop

# Borrar rama local (opcional)
git branch -d feature/nombre-de-tu-feature

# Borrar rama remota (opcional)
git push origin --delete feature/nombre-de-tu-feature
```

---

## 🤖 Guía para Herramientas IA

### Claude Code (CLI)

**Iniciar sesión con GitFlow:**
```bash
# Al inicio de sesión, Claude Code puede ver el git status
# Configurar para trabajar en una feature

# 1. Crear feature branch
git checkout develop
git pull origin develop
git checkout -b feature/mi-feature

# 2. Decirle a Claude Code qué hacer
claude code
# En la conversación:
"Vamos a trabajar en la feature de [descripción].
Estamos en la rama feature/mi-feature basada en develop.
Cuando termines de hacer cambios, haz commit con un mensaje descriptivo."
```

**Claude Code hará commits automáticamente cuando:**
- Le pidas explícitamente
- Complete una tarea significativa
- Detecte que es momento de commitear

**Formato de commits con Claude Code:**
```bash
# Claude Code usa este formato por defecto:
feat: descripción corta

- Cambio 1
- Cambio 2
- Cambio 3

Co-Authored-By: Claude Sonnet 4.5 <noreply@anthropic.com>
```

**Comandos útiles en Claude Code:**
```
"Crea una rama feature/nombre-feature desde develop"
"Haz commit de estos cambios"
"Crea un PR hacia develop"
"Actualiza develop y mergea los cambios"
```

---

### Cursor

**Setup inicial:**
```bash
# 1. Abrir Cursor en el proyecto
cursor .

# 2. En la terminal de Cursor:
git checkout develop
git pull origin develop
git checkout -b feature/mi-feature

# 3. En Cursor AI (Cmd+K o Ctrl+K):
# "Implementa [funcionalidad] siguiendo la estructura del proyecto"
```

**Hacer commits con Cursor:**

**Opción 1: Terminal integrada**
```bash
git add .
git commit -m "feat: tu mensaje"
git push -u origin feature/mi-feature
```

**Opción 2: Source Control (GUI)**
1. Click en icono de Git (izquierda)
2. Stage cambios (+ en archivos)
3. Escribir mensaje de commit
4. Commit
5. Push

**Comandos útiles con Cursor AI:**
```
# En el chat de Cursor:
"Ayúdame a hacer commit de estos cambios con un mensaje apropiado"
"Crea un PR hacia develop usando gh cli"
"Revisa los cambios antes de commitear"
```

---

### GitHub Copilot / Codex

**Workflow con Copilot:**

```bash
# 1. Setup de rama
git checkout develop
git pull origin develop
git checkout -b feature/mi-feature

# 2. Trabajar normalmente con Copilot sugiriendo código

# 3. Commits
git add .
git commit -m "feat: descripción"

# Copilot puede ayudar con mensajes de commit
# Escribe "feat: " y Copilot sugerirá el resto
```

**Usar Copilot para generar mensajes de commit:**
1. `git add .`
2. `git commit -m "`
3. Copilot sugerirá mensaje basado en cambios
4. Acepta o modifica

---

### Cline (VSCode Extension)

**Setup:**
```bash
# Terminal en VSCode
git checkout -b feature/mi-feature

# Cline puede:
# - Ver git status
# - Hacer commits
# - Crear PRs
```

**Comandos para Cline:**
```
"Crea una rama feature/nombre desde develop"
"Implementa [funcionalidad]"
"Cuando termines, haz commit con mensaje descriptivo"
"Crea un PR hacia develop"
```

---

## 📋 Convenciones de Nombres

### Ramas

```bash
# Features (nuevas funcionalidades)
feature/langgraph-agent
feature/qdrant-integration
feature/langchain-tools
feature/checkpointer-postgres
feature/frontend-geolocation

# Bugfixes (corrección de bugs)
bugfix/rag-search-error
bugfix/api-cors-issue
bugfix/frontend-rendering

# Hotfixes (arreglos urgentes en producción)
hotfix/critical-api-error
hotfix/security-patch

# Releases (preparación de versión)
release/v1.0.0
release/v1.1.0
```

### Commits

Usamos **Conventional Commits**:

```bash
# Formato:
tipo: descripción corta

- Detalle 1
- Detalle 2

# Tipos:
feat:     Nueva funcionalidad
fix:      Corrección de bug
docs:     Cambios en documentación
style:    Formato, espacios, etc (no afecta lógica)
refactor: Refactorización de código
test:     Agregar o modificar tests
chore:    Tareas de mantenimiento

# Ejemplos:
git commit -m "feat: implementar nodo classifier en LangGraph"
git commit -m "fix: corregir error en búsqueda RAG"
git commit -m "docs: actualizar guía de integración"
git commit -m "refactor: simplificar lógica de routing"
git commit -m "test: agregar tests para agent_service"
```

---

## 🎯 Workflow por Persona

### Persona 1 (LangGraph Agent)

```bash
# Día 1: Diseño
git checkout develop
git pull origin develop
git checkout -b feature/langgraph-architecture
# ... trabajar en diseño ...
git add docs/langgraph-design.md
git commit -m "docs: diseñar arquitectura de LangGraph agent"
git push -u origin feature/langgraph-architecture
gh pr create --base develop --title "Docs: Arquitectura LangGraph"

# Día 2-3: Implementación
git checkout develop
git pull origin develop
git checkout -b feature/langgraph-agent
# ... implementar agent ...
git add backend/app/services/langgraph_agent.py
git commit -m "feat: implementar grafo LangGraph con nodos básicos"
git push -u origin feature/langgraph-agent

# Día 4: Checkpointer
git checkout feature/langgraph-agent
# ... integrar checkpointer ...
git add backend/app/services/langgraph_agent.py
git commit -m "feat: integrar PostgreSQL checkpointer en agent"
git push

# Día 5: PR final
gh pr create --base develop --title "Feature: LangGraph Agent Completo"
```

### Persona 2 (RAG + Tools)

```bash
# Día 1: Setup Qdrant
git checkout develop
git pull origin develop
git checkout -b feature/qdrant-setup
# ... setup Qdrant, cargar datos ...
git add backend/.env.example
git commit -m "feat: configurar Qdrant Cloud y cargar datos

- Setup cluster en Qdrant Cloud
- Ejecutar prepare_qdrant.py exitosamente
- ~1000 documentos indexados
- Actualizar .env.example con variables"
git push -u origin feature/qdrant-setup
gh pr create --base develop --title "Feature: Qdrant Setup y Datos"

# Día 2: Tools
git checkout develop
git pull origin develop
git checkout -b feature/langchain-tools
# ... crear tools ...
git add backend/app/services/tools.py
git commit -m "feat: crear LangChain tools para búsqueda

- Tool buscar_medicamento
- Tool buscar_farmacias_turno
- Tests unitarios de tools"
git push -u origin feature/langchain-tools
gh pr create --base develop --title "Feature: LangChain Tools"

# Día 3: Optimizaciones
git checkout develop
git pull origin develop
git checkout -b feature/rag-optimizations
# ... optimizar RAG ...
git push -u origin feature/rag-optimizations
```

### TÚ (Coordinador)

```bash
# Revisar PRs
gh pr list
gh pr view 1
gh pr review 1 --approve
gh pr merge 1

# Crear releases
git checkout develop
git pull origin develop
git checkout -b release/v1.0.0
# ... preparar release ...
git commit -m "chore: preparar release v1.0.0"
git push -u origin release/v1.0.0

# Mergear a main
git checkout main
git merge release/v1.0.0
git tag v1.0.0
git push origin main --tags

# Actualizar develop
git checkout develop
git merge main
git push origin develop
```

---

## 🔀 Pull Request Template

Cuando crees un PR, usa este template:

```markdown
## Descripción
Breve descripción de los cambios

## Tipo de Cambio
- [ ] 🎨 Feature (nueva funcionalidad)
- [ ] 🐛 Bugfix (corrección de bug)
- [ ] 📚 Docs (documentación)
- [ ] ♻️ Refactor
- [ ] ✅ Tests

## Cambios Realizados
- Cambio 1
- Cambio 2
- Cambio 3

## Testing
- [ ] Probado localmente
- [ ] Tests unitarios agregados/actualizados
- [ ] Tests E2E pasando

## Checklist
- [ ] Código sigue convenciones del proyecto
- [ ] Sin warnings o errores
- [ ] Documentación actualizada
- [ ] Branch actualizado con develop

## Screenshots (si aplica)
<!-- Capturas de pantalla -->

## Notas Adicionales
<!-- Cualquier información adicional -->
```

---

## ⚠️ Reglas Importantes

### ✅ SÍ hacer:

1. **Siempre trabajar en ramas feature/**
   ```bash
   git checkout -b feature/mi-feature
   ```

2. **Mantener commits pequeños y descriptivos**
   ```bash
   git commit -m "feat: agregar función específica"
   # NO: git commit -m "cambios"
   ```

3. **Actualizar develop antes de crear feature**
   ```bash
   git checkout develop
   git pull origin develop
   git checkout -b feature/nueva-feature
   ```

4. **Hacer PR para todo cambio**
   - Nunca commitear directo a `develop` o `main`

5. **Revisar PRs de compañeros**
   ```bash
   gh pr review 1 --comment --body "LGTM! 👍"
   ```

### ❌ NO hacer:

1. **NO commitear directo a main o develop**
   ```bash
   # ❌ NUNCA
   git checkout main
   git commit -m "cambios"
   ```

2. **NO hacer force push**
   ```bash
   # ❌ NUNCA (a menos que sepas lo que haces)
   git push --force
   ```

3. **NO commitear archivos sensibles**
   ```bash
   # ❌ NUNCA
   git add .env
   git add backend/.env
   ```

4. **NO crear ramas sin prefijo**
   ```bash
   # ❌ MAL
   git checkout -b mi-feature

   # ✅ BIEN
   git checkout -b feature/mi-feature
   ```

5. **NO hacer merge sin PR**
   ```bash
   # ❌ MAL
   git checkout develop
   git merge feature/mi-feature

   # ✅ BIEN
   gh pr create --base develop
   gh pr merge 1
   ```

---

## 🔧 Comandos Útiles

### Verificar Estado

```bash
# Ver rama actual
git branch

# Ver todas las ramas (local y remota)
git branch -a

# Ver estado de cambios
git status

# Ver diferencias
git diff

# Ver log
git log --oneline --graph --all
```

### Actualizar Ramas

```bash
# Actualizar develop
git checkout develop
git pull origin develop

# Actualizar tu feature con cambios de develop
git checkout feature/mi-feature
git merge develop
# o
git rebase develop
```

### Limpiar Ramas

```bash
# Listar ramas locales
git branch

# Borrar rama local
git branch -d feature/nombre

# Borrar rama remota
git push origin --delete feature/nombre

# Limpiar ramas remotas eliminadas
git fetch --prune
```

### Deshacer Cambios

```bash
# Deshacer cambios no commiteados
git checkout -- archivo.py

# Deshacer último commit (mantener cambios)
git reset --soft HEAD~1

# Deshacer último commit (eliminar cambios)
git reset --hard HEAD~1

# Recuperar archivo de otro branch
git checkout develop -- archivo.py
```

---

## 🚨 Resolución de Conflictos

### Cuando hay conflictos al mergear develop:

```bash
# 1. Actualizar develop
git checkout develop
git pull origin develop

# 2. Volver a tu feature
git checkout feature/mi-feature

# 3. Mergear develop
git merge develop

# 4. Si hay conflictos, resolverlos manualmente
# Abrir archivos con conflictos:
# <<<<<<< HEAD
# Tu código
# =======
# Código de develop
# >>>>>>> develop

# 5. Después de resolver:
git add .
git commit -m "merge: resolver conflictos con develop"
git push
```

---

## 📊 Dashboard de PRs

### Listar PRs

```bash
# Ver todos los PRs
gh pr list

# Ver PRs por estado
gh pr list --state open
gh pr list --state closed

# Ver detalles de un PR
gh pr view 1

# Ver diff de un PR
gh pr diff 1
```

### Revisar PRs

```bash
# Aprobar
gh pr review 1 --approve

# Comentar
gh pr review 1 --comment --body "Se ve bien, solo un pequeño cambio..."

# Solicitar cambios
gh pr review 1 --request-changes --body "Necesita correcciones en..."

# Mergear
gh pr merge 1

# Mergear con squash
gh pr merge 1 --squash

# Mergear con rebase
gh pr merge 1 --rebase
```

---

## 🎓 Tips para Trabajo con IA

### Claude Code

```bash
# Claude Code entiende git context
# Al inicio de conversación, automáticamente verá:
# - Rama actual
# - Cambios no commiteados
# - Estado de git

# Comandos útiles:
"Crea un commit con estos cambios"
"Actualiza develop y crea una feature branch"
"Revisa los cambios antes de commitear"
"Crea un PR hacia develop"
```

### Cursor / Cline

```bash
# En el chat:
"Haz commit de estos cambios siguiendo conventional commits"
"Crea un PR con título y descripción apropiados"
"Revisa si hay conflictos con develop"
```

### General (todas las herramientas)

**Antes de empezar sesión:**
```bash
git checkout develop
git pull origin develop
git checkout -b feature/nombre-descriptivo
```

**Decir a la IA:**
```
"Estamos en la rama feature/[nombre] basada en develop.
Vamos a implementar [funcionalidad].
Cuando termines, haz commit con mensaje descriptivo siguiendo conventional commits."
```

**Al terminar:**
```
"Haz commit de los cambios"
"Crea un PR hacia develop"
"Lista los PRs abiertos"
```

---

## 📞 Soporte

**¿Problemas con Git?**
- Lee esta guía
- Consulta con el coordinador
- Google: "git [tu problema]"
- GitHub Docs: https://docs.github.com

**¿Dudas sobre workflow?**
- Revisa la sección correspondiente a tu herramienta
- Pregunta en el canal del equipo
- Revisa PRs anteriores como ejemplo

---

## ✅ Checklist por Sesión de Trabajo

Antes de empezar:
- [ ] `git checkout develop`
- [ ] `git pull origin develop`
- [ ] `git checkout -b feature/nombre`

Durante el trabajo:
- [ ] Commits frecuentes y descriptivos
- [ ] Mensajes siguiendo conventional commits
- [ ] Testing de cambios localmente

Al terminar:
- [ ] `git push -u origin feature/nombre`
- [ ] Crear PR hacia develop
- [ ] Solicitar review si es necesario

---

**¡Listo para trabajar con GitFlow!** 🚀

Para más información, consulta: `docs/PLAN_DE_ACCION.md`
