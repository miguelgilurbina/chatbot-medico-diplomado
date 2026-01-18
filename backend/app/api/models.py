from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime


# ============================================================================
# Chat Models
# ============================================================================

class ChatRequest(BaseModel):
    """Request model for chat endpoint."""
    user_id: str = Field(..., description="Unique user identifier")
    message: str = Field(..., min_length=1, description="User message")
    session_id: Optional[str] = Field(None, description="Conversation session ID")

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "user_id": "user_123",
                    "message": "¿Qué farmacias están de turno en Santiago?",
                    "session_id": "session_abc"
                }
            ]
        }
    }


class SourceReference(BaseModel):
    """Reference to a source used in the response."""
    type: str = Field(..., description="Source type: 'pharmacy', 'medicine', 'general'")
    content: str = Field(..., description="Source content or description")
    metadata: Optional[Dict[str, Any]] = Field(None, description="Additional metadata")


class ChatResponse(BaseModel):
    """Response model for chat endpoint."""
    answer: str = Field(..., description="Bot response")
    session_id: str = Field(..., description="Conversation session ID")
    sources: List[SourceReference] = Field(default_factory=list, description="Sources used")
    timestamp: datetime = Field(default_factory=datetime.utcnow)

    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "answer": "Aquí están las farmacias de turno en Santiago...",
                    "session_id": "session_abc",
                    "sources": [
                        {
                            "type": "pharmacy",
                            "content": "Farmacia Cruz Verde - Av. Providencia 123",
                            "metadata": {"comuna": "Providencia"}
                        }
                    ],
                    "timestamp": "2024-01-16T10:30:00Z"
                }
            ]
        }
    }


# ============================================================================
# Pharmacy Models
# ============================================================================

class PharmacyInfo(BaseModel):
    """Information about a pharmacy."""
    local_id: str
    local_nombre: str
    local_direccion: str
    comuna_nombre: str
    localidad_nombre: Optional[str] = None
    local_telefono: Optional[str] = None
    local_lat: Optional[float] = None
    local_lng: Optional[float] = None
    funcionamiento_hora_apertura: Optional[str] = None
    funcionamiento_hora_cierre: Optional[str] = None
    fecha: Optional[str] = None


class PharmacySearchResponse(BaseModel):
    """Response for pharmacy search."""
    pharmacies: List[PharmacyInfo]
    total: int
    comuna: Optional[str] = None
    region: Optional[str] = None


# ============================================================================
# Medicine Models
# ============================================================================

class MedicineInfo(BaseModel):
    """Information about a medicine from vademecum."""
    name: str
    active_ingredient: Optional[str] = None
    therapeutic_class: Optional[str] = None
    indication: Optional[str] = None
    dosage: Optional[str] = None
    contraindications: Optional[str] = None
    side_effects: Optional[str] = None
    warnings: Optional[str] = None


class MedicineSearchResponse(BaseModel):
    """Response for medicine search."""
    medicines: List[MedicineInfo]
    total: int
    query: str


# ============================================================================
# Health Check Models
# ============================================================================

class HealthResponse(BaseModel):
    """Health check response."""
    status: str = "healthy"
    version: str
    environment: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    services: Dict[str, str] = Field(
        default_factory=dict,
        description="Status of dependent services"
    )


# ============================================================================
# Error Models
# ============================================================================

class ErrorResponse(BaseModel):
    """Standard error response."""
    error: str
    detail: Optional[str] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
