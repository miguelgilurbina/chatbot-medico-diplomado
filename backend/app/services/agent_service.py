from typing import Dict, Any, List, Optional
from datetime import datetime
import logging
import uuid

from app.core.config import settings
from app.services.minsal_client import minsal_client
from app.services.rag_service import rag_service

logger = logging.getLogger(__name__)


class AgentService:
    """
    Service for managing the LangGraph conversational agent.

    This is a MOCK implementation. Your teammate (Persona 1) will provide
    the real LangGraph agent with proper state management and checkpointing.
    """

    def __init__(self):
        self.mock_mode = True
        # In real implementation:
        # - Initialize LangGraph agent
        # - Setup PostgreSQL checkpointer
        # - Configure tools (MINSAL API, RAG search)
        logger.info("AgentService initialized in MOCK mode")

    async def chat(
        self,
        user_id: str,
        message: str,
        session_id: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Process a chat message and return agent response.

        Args:
            user_id: Unique user identifier
            message: User's message
            session_id: Optional session ID for conversation continuity

        Returns:
            Dictionary with answer, session_id, and sources
        """
        # Generate session_id if not provided
        if not session_id:
            session_id = f"session_{user_id}_{uuid.uuid4().hex[:8]}"

        logger.info(f"Processing message for user {user_id}, session {session_id}")

        if self.mock_mode:
            return await self._mock_chat(user_id, message, session_id)

        # Real implementation will:
        # 1. Load conversation state from PostgreSQL checkpointer
        # 2. Invoke LangGraph agent with message
        # 3. Agent decides which tools to call (MINSAL API, RAG, or respond directly)
        # 4. Save updated state to checkpointer
        # 5. Return response with sources
        pass

    async def _mock_chat(
        self,
        user_id: str,
        message: str,
        session_id: str
    ) -> Dict[str, Any]:
        """
        Mock implementation for development/testing.

        Simulates agent behavior by detecting keywords and calling appropriate services.
        """
        message_lower = message.lower()
        answer = ""
        sources = []

        # Detect intent based on keywords
        if any(keyword in message_lower for keyword in ["farmacia", "turno", "guardia", "farmacy"]):
            # Pharmacy query
            comuna = self._extract_comuna(message_lower)
            pharmacies = await minsal_client.get_on_duty_pharmacies(comuna)

            if pharmacies:
                answer = self._format_pharmacy_response(pharmacies, comuna)
                sources = [
                    {
                        "type": "pharmacy",
                        "content": f"{p['local_nombre']} - {p['local_direccion']}",
                        "metadata": {"comuna": p.get("comuna_nombre")}
                    }
                    for p in pharmacies[:3]  # Limit to 3 sources
                ]
            else:
                answer = f"No encontré farmacias de turno{f' en {comuna}' if comuna else ''}. ¿Puedes especificar la comuna?"

        elif any(keyword in message_lower for keyword in ["medicamento", "medicina", "droga", "pastilla", "remedio"]):
            # Check for medical recommendation request (should refuse)
            if any(keyword in message_lower for keyword in ["recomendar", "qué tomar", "que tomar", "deberia tomar", "puedo tomar"]):
                answer = (
                    "⚠️ No puedo recomendar medicamentos. "
                    "Para obtener una recomendación médica adecuada, por favor consulta con un profesional de la salud. "
                    "Puedo ayudarte a buscar información general sobre medicamentos específicos si lo deseas."
                )
            else:
                # Medicine information query
                medicine_name = self._extract_medicine_name(message_lower)
                medicines = await rag_service.search_medicines(medicine_name, limit=2)

                if medicines:
                    answer = self._format_medicine_response(medicines)
                    sources = [
                        {
                            "type": "medicine",
                            "content": m["name"],
                            "metadata": {"therapeutic_class": m.get("therapeutic_class")}
                        }
                        for m in medicines
                    ]
                else:
                    answer = f"No encontré información sobre '{medicine_name}'. ¿Puedes verificar el nombre?"

        else:
            # General query or greeting
            answer = (
                "Hola! Soy tu asistente médico virtual. Puedo ayudarte con:\n\n"
                "🏥 Buscar farmacias de turno en tu comuna\n"
                "💊 Consultar información sobre medicamentos\n\n"
                "**Importante:** No puedo recomendar tratamientos. Para diagnósticos y recomendaciones, "
                "consulta siempre con un profesional de la salud.\n\n"
                "¿En qué puedo ayudarte?"
            )

        return {
            "answer": answer,
            "session_id": session_id,
            "sources": sources,
            "timestamp": datetime.utcnow()
        }

    def _extract_comuna(self, message: str) -> Optional[str]:
        """Extract comuna name from message (simple keyword matching)."""
        comunas_comunes = [
            "santiago", "providencia", "las condes", "vitacura", "ñuñoa",
            "maipú", "la florida", "puente alto", "peñalolén", "la reina"
        ]

        for comuna in comunas_comunes:
            if comuna in message:
                return comuna.title()
        return None

    def _extract_medicine_name(self, message: str) -> str:
        """Extract medicine name from message (simple approach)."""
        # Remove common words
        stop_words = ["medicamento", "medicina", "sobre", "información", "qué", "que", "es", "el", "la"]
        words = message.split()
        filtered = [w for w in words if w not in stop_words and len(w) > 2]

        return filtered[0] if filtered else "aspirina"  # Default

    def _format_pharmacy_response(self, pharmacies: List[Dict], comuna: Optional[str]) -> str:
        """Format pharmacy data into a readable response."""
        if not pharmacies:
            return "No encontré farmacias de turno."

        response = f"**Farmacias de turno{f' en {comuna}' if comuna else ''}:**\n\n"

        for i, pharmacy in enumerate(pharmacies[:5], 1):  # Limit to 5
            response += f"{i}. **{pharmacy['local_nombre']}**\n"
            response += f"   📍 {pharmacy['local_direccion']}, {pharmacy['comuna_nombre']}\n"
            if pharmacy.get('local_telefono'):
                response += f"   📞 {pharmacy['local_telefono']}\n"
            if pharmacy.get('funcionamiento_hora_apertura'):
                response += f"   🕒 {pharmacy['funcionamiento_hora_apertura']} - {pharmacy['funcionamiento_hora_cierre']}\n"
            response += "\n"

        return response

    def _format_medicine_response(self, medicines: List[Dict]) -> str:
        """Format medicine data into a readable response."""
        if not medicines:
            return "No encontré información sobre ese medicamento."

        medicine = medicines[0]  # Focus on first result

        response = f"**{medicine['name']}**\n\n"

        if medicine.get('active_ingredient'):
            response += f"**Principio activo:** {medicine['active_ingredient']}\n\n"

        if medicine.get('therapeutic_class'):
            response += f"**Clase terapéutica:** {medicine['therapeutic_class']}\n\n"

        if medicine.get('indication'):
            response += f"**Indicaciones:** {medicine['indication']}\n\n"

        if medicine.get('dosage'):
            response += f"**Dosificación:** {medicine['dosage']}\n\n"

        if medicine.get('warnings'):
            response += f"⚠️ **Advertencias:** {medicine['warnings']}\n\n"

        response += "\n**Recuerda:** Esta es información general. Siempre consulta con un profesional de la salud antes de tomar cualquier medicamento."

        return response


# Global service instance
agent_service = AgentService()
