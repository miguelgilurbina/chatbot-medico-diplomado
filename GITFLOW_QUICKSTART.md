# 🚀 GitFlow Quick Start

**Para:** Trabajo rápido con Claude Code, Cursor, Copilot, etc.

---

## ⚡ Comandos Esenciales

### Iniciar Nueva Feature

```bash
git checkout develop && git pull origin develop && git checkout -b feature/nombre-descriptivo
```

### Commit y Push

```bash
git add . && git commit -m "feat: descripción" && git push -u origin $(git branch --show-current)
```

### Crear PR

```bash
gh pr create --base develop --title "Feature: Tu Título" --body "Descripción"
```

### Actualizar con Develop

```bash
git checkout develop && git pull origin develop && git checkout - && git merge develop
```

---

## 🤖 Por Herramienta IA

### Claude Code

**Al inicio:**
```bash
# Claude Code verá automáticamente el estado de git
git checkout develop && git pull origin develop && git checkout -b feature/mi-feature
```

**Durante trabajo:**
```
Claude: "Implementa [funcionalidad]"
Cuando termine: "Haz commit con mensaje descriptivo"
```

**Al terminar:**
```
"Crea un PR hacia develop con título y descripción apropiados"
```

---

### Cursor

**Setup:**
```bash
# Terminal en Cursor
git checkout develop && git pull origin develop && git checkout -b feature/mi-feature
```

**En Cursor AI (Cmd+K):**
```
"Implementa [funcionalidad] siguiendo la estructura del proyecto"
```

**Commit (Terminal o GUI):**
```bash
git add . && git commit -m "feat: descripción" && git push -u origin feature/mi-feature
```

**Crear PR:**
```bash
gh pr create --base develop --title "Feature: Título"
```

---

### Copilot / Codex

**Setup:**
```bash
git checkout develop && git pull origin develop && git checkout -b feature/mi-feature
```

**Trabajo normal con sugerencias de Copilot**

**Commit (Copilot ayuda con mensaje):**
```bash
git add .
git commit -m "  # Copilot sugerirá mensaje
git push -u origin feature/mi-feature
```

---

### Cline (VSCode)

**En terminal VSCode:**
```bash
git checkout develop && git pull origin develop && git checkout -b feature/mi-feature
```

**En Cline chat:**
```
"Implementa [funcionalidad]"
"Cuando termines, haz commit con mensaje descriptivo"
"Crea un PR hacia develop"
```

---

## 📋 Checklist por Sesión

**Inicio:**
- [ ] `git checkout develop`
- [ ] `git pull origin develop`
- [ ] `git checkout -b feature/nombre`

**Durante:**
- [ ] Commits frecuentes
- [ ] Mensajes descriptivos
- [ ] Testing local

**Fin:**
- [ ] `git push -u origin feature/nombre`
- [ ] Crear PR
- [ ] Solicitar review

---

## 🎯 Nombres de Ramas

```bash
feature/langgraph-agent          # ✅ BIEN
feature/qdrant-setup             # ✅ BIEN
bugfix/rag-search-error          # ✅ BIEN

mi-feature                       # ❌ MAL (sin prefijo)
feature-langgraph               # ❌ MAL (guión en vez de /)
```

---

## 💬 Mensajes de Commit

```bash
# ✅ BIEN
"feat: implementar nodo classifier"
"fix: corregir error en búsqueda RAG"
"docs: actualizar guía de setup"

# ❌ MAL
"cambios"
"update"
"fix bug"
```

---

## 🔥 Comandos de Emergencia

**Deshacer último commit (mantener cambios):**
```bash
git reset --soft HEAD~1
```

**Deshacer cambios no commiteados:**
```bash
git checkout -- archivo.py
```

**Actualizar feature con develop:**
```bash
git checkout develop && git pull origin develop && git checkout - && git merge develop
```

**Ver diferencias antes de commit:**
```bash
git diff
```

---

## 📚 Documentación Completa

Para detalles completos, lee:

- **GitFlow completo:** `docs/GITFLOW_GUIDE.md`
- **Guía de inicio:** `EMPEZAR_AQUI.md`
- **Plan de acción:** `docs/PLAN_DE_ACCION.md`

---

**¿Dudas?** Lee `docs/GITFLOW_GUIDE.md` o pregunta al equipo.
