# API Documentation - ChatBot Médico

Base URL: `http://localhost:8000/api/v1` (development)
Production: `https://your-app.fly.dev/api/v1`

## Authentication

No authentication required for development.
**TODO**: Implement API key or JWT authentication for production.

## Endpoints

### 1. Health Check

**GET** `/health`

Check API health and service status.

**Response:**
```json
{
  "status": "healthy",
  "version": "1.0.0",
  "environment": "development",
  "timestamp": "2024-01-16T10:30:00Z",
  "services": {
    "api": "operational",
    "database": "not_configured",
    "openai": "operational",
    "qdrant": "not_configured"
  }
}
```

---

### 2. Chat

**POST** `/chat`

Main conversational endpoint. Maintains session history.

**Request:**
```json
{
  "user_id": "user_123",
  "message": "¿Qué farmacias están de turno en Providencia?",
  "session_id": "session_abc"  // Optional
}
```

**Response:**
```json
{
  "answer": "**Farmacias de turno en Providencia:**\n\n1. **Farmacia Cruz Verde**\n   📍 Av. Providencia 1234...",
  "session_id": "session_abc",
  "sources": [
    {
      "type": "pharmacy",
      "content": "Farmacia Cruz Verde - Av. Providencia 1234",
      "metadata": {
        "comuna": "Providencia"
      }
    }
  ],
  "timestamp": "2024-01-16T10:30:00Z"
}
```

**Examples:**

1. **Pharmacy Query:**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "message": "Farmacias de turno en Santiago"
  }'
```

2. **Medicine Query:**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "message": "¿Qué es la aspirina?"
  }'
```

3. **Medical Recommendation (should refuse):**
```bash
curl -X POST http://localhost:8000/api/v1/chat \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "message": "¿Qué debería tomar para el dolor de cabeza?"
  }'
```

Response:
```json
{
  "answer": "⚠️ No puedo recomendar medicamentos. Para obtener una recomendación médica adecuada, por favor consulta con un profesional de la salud...",
  ...
}
```

---

### 3. Search Pharmacies

**GET** `/pharmacies`

Direct search of pharmacies using MINSAL API.

**Query Parameters:**
- `comuna` (optional): Filter by comuna (e.g., "Providencia")
- `region` (optional): Filter by region (e.g., "Metropolitana")
- `on_duty` (optional, boolean): Only show on-duty pharmacies

**Example:**
```bash
curl "http://localhost:8000/api/v1/pharmacies?comuna=Providencia&on_duty=true"
```

**Response:**
```json
{
  "pharmacies": [
    {
      "local_id": "1",
      "local_nombre": "Farmacia Cruz Verde",
      "local_direccion": "Av. Providencia 1234",
      "comuna_nombre": "Providencia",
      "localidad_nombre": "Santiago",
      "local_telefono": "+56 2 2222 3333",
      "local_lat": -33.4372,
      "local_lng": -70.6506,
      "funcionamiento_hora_apertura": "00:00",
      "funcionamiento_hora_cierre": "23:59",
      "fecha": "2024-01-16"
    }
  ],
  "total": 1,
  "comuna": "Providencia",
  "region": null
}
```

---

### 4. Search Medicines

**GET** `/medicines/search`

Search medicines in vademecum using RAG.

**Query Parameters:**
- `query` (required): Medicine name or search term
- `limit` (optional, default=5): Max results (1-20)

**Example:**
```bash
curl "http://localhost:8000/api/v1/medicines/search?query=aspirina&limit=3"
```

**Response:**
```json
{
  "medicines": [
    {
      "name": "Aspirina (Ácido Acetilsalicílico)",
      "active_ingredient": "Ácido acetilsalicílico 500mg",
      "therapeutic_class": "Analgésico, antipirético, antiinflamatorio",
      "indication": "Alivio sintomático del dolor leve a moderado, fiebre, inflamación",
      "dosage": "Adultos: 500-1000mg cada 4-6 horas. Máximo 4g/día",
      "contraindications": "Úlcera péptica activa, hemofilia...",
      "side_effects": "Malestar gastrointestinal, náuseas, sangrado",
      "warnings": "No administrar en niños con varicela o influenza..."
    }
  ],
  "total": 1,
  "query": "aspirina"
}
```

---

## Error Responses

All endpoints return errors in this format:

```json
{
  "error": "Error message",
  "detail": "Detailed error description",
  "timestamp": "2024-01-16T10:30:00Z"
}
```

**Common Status Codes:**
- `200`: Success
- `400`: Bad Request (invalid parameters)
- `404`: Not Found
- `500`: Internal Server Error

---

## Interactive Documentation

Visit `/docs` for Swagger UI interactive documentation.
Visit `/redoc` for ReDoc documentation.

---

## Rate Limiting

**TODO**: Not implemented in development.
Production should implement rate limiting per user_id.

---

## CORS

Allowed origins (configured in `.env`):
- `http://localhost:3000` (development frontend)
- `https://*.vercel.app` (production frontend)

---

## LangServe Integration

**TODO**: When LangGraph agent is ready, additional endpoints will be available:

- `POST /agent/invoke` - Invoke agent synchronously
- `POST /agent/stream` - Stream agent responses

These endpoints follow LangServe conventions.
