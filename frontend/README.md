# Frontend - ChatBot Médico

Next.js application para la interfaz conversacional del ChatBot Médico.

## 🚀 Quick Start

```bash
# Instalar dependencias
npm install

# Configurar variables de entorno
cp .env.local.example .env.local

# Ejecutar en desarrollo
npm run dev

# Abrir http://localhost:3000
```

## 📁 Estructura

```
frontend/
├── app/                    # Next.js App Router
│   ├── page.tsx           # Página principal (chat)
│   ├── layout.tsx         # Layout global
│   └── globals.css        # Estilos globales
├── components/            # Componentes React
│   ├── ChatInterface.tsx  # Componente principal del chat
│   └── MessageBubble.tsx  # Burbuja de mensaje
├── lib/                   # Utilidades
│   └── api.ts            # Cliente API
├── public/               # Assets estáticos
└── package.json
```

## 🔧 Tecnologías

- **Next.js 14** - React framework con App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **Axios** - HTTP client
- **date-fns** - Date formatting

## 🎨 Componentes

### ChatInterface

Componente principal que maneja la interfaz de chat completa.

**Features:**
- Input para mensajes
- Display de historial
- Auto-scroll al último mensaje
- Loading state
- Error handling
- Session management

### MessageBubble

Componente para renderizar un mensaje individual.

**Props:**
- `message: string` - Contenido del mensaje
- `isUser: boolean` - Si es mensaje del usuario o del bot
- `timestamp: Date` - Timestamp del mensaje
- `sources?: SourceReference[]` - Fuentes citadas (opcional)

## 🔌 API Client

El cliente API está en `lib/api.ts` y proporciona:

```typescript
// Enviar mensaje al chat
await apiClient.chat({
  user_id: "user_123",
  message: "Hola",
  session_id: "session_abc"
});

// Buscar farmacias
await apiClient.searchPharmacies("Providencia", undefined, true);

// Buscar medicamentos
await apiClient.searchMedicines("aspirina", 5);

// Health check
await apiClient.healthCheck();
```

## 🎨 Personalización

### Colores

Los colores están definidos en `tailwind.config.js`:

```javascript
colors: {
  primary: {
    50: '#f0f9ff',
    // ... más tonos
    900: '#0c4a6e',
  }
}
```

Para cambiar el color primario, edita este archivo.

### Estilos

Usando Tailwind CSS. Para estilos globales, edita `app/globals.css`.

## 🧪 Testing

```bash
# TODO: Configurar Jest + React Testing Library
npm test
```

## 🏗️ Build

```bash
# Build para producción
npm run build

# Ejecutar producción localmente
npm start
```

## 📦 Deploy

### Vercel (Recomendado)

1. **Desde GitHub:**
   - Push código a GitHub
   - Conectar repo en Vercel
   - Configurar `NEXT_PUBLIC_API_URL` en environment variables
   - Deploy automático

2. **Con CLI:**
   ```bash
   npm install -g vercel
   vercel login
   vercel
   ```

Ver `docs/DEPLOYMENT.md` para instrucciones detalladas.

## 🔐 Environment Variables

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api/v1
```

**Importante:** Variables que empiezan con `NEXT_PUBLIC_` son expuestas al browser.

## 🐛 Troubleshooting

### Error: Cannot connect to API

1. Verificar que el backend esté corriendo (http://localhost:8000)
2. Verificar `NEXT_PUBLIC_API_URL` en `.env.local`
3. Revisar CORS en el backend

### Error: Module not found

```bash
rm -rf node_modules package-lock.json
npm install
```

### Build errors

```bash
npm run lint
npm run build
```

## 📚 Recursos

- [Next.js Docs](https://nextjs.org/docs)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [TypeScript](https://www.typescriptlang.org/docs)

## 🔜 Mejoras Futuras

- [ ] Tests con Jest + React Testing Library
- [ ] Mapa para mostrar farmacias (Google Maps)
- [ ] Dark mode
- [ ] PWA support
- [ ] Notificaciones
- [ ] Export de conversación
- [ ] Mejor manejo de errores de red
- [ ] Optimización de performance (code splitting)
