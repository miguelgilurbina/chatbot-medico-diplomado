from typing import List, Dict, Any, Optional
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Importar módulo RAG del compañero (integrado)
try:
    from app.rag.rag_modulo3 import build_rag_components, answer_question
    RAG_AVAILABLE = True
except Exception as e:
    logger.warning(f"RAG module not available: {e}. Running in MOCK mode.")
    RAG_AVAILABLE = False


class RAGService:
    """
    RAG Service for querying medicine information from vademecum.

    Integra el módulo RAG del compañero con búsqueda semántica en Qdrant.
    Fallback a MOCK si RAG no está configurado.
    """

    def __init__(self):
        self.collection_name = settings.QDRANT_COLLECTION_NAME
        self.mock_mode = not RAG_AVAILABLE

        if not self.mock_mode:
            try:
                # Inicializar componentes RAG
                self.llm, self.rewrite_chain, self.vector_store = build_rag_components()
                logger.info("✅ RAGService initialized with Qdrant vector store")
            except Exception as e:
                logger.error(f"Failed to initialize RAG components: {e}")
                logger.info("Falling back to MOCK mode")
                self.mock_mode = True
        else:
            logger.info("RAGService initialized in MOCK mode")

    async def search_medicines(
        self,
        query: str,
        limit: int = 5
    ) -> List[Dict[str, Any]]:
        """
        Search for medicines in the vademecum using semantic search.

        Args:
            query: Search query (e.g., "aspirina", "ibuprofeno")
            limit: Maximum number of results

        Returns:
            List of medicine information dictionaries
        """
        if self.mock_mode:
            logger.info(f"Mock search for: {query}")
            return self._mock_search(query, limit)

        try:
            # Usar RAG real del compañero
            logger.info(f"🔍 RAG search for: {query}")
            answer = answer_question(query, self.vector_store, self.llm, self.rewrite_chain)

            # Extraer información de la respuesta
            # El módulo del compañero retorna texto formateado, necesitamos estructurarlo
            return self._parse_rag_response(answer, query, limit)

        except Exception as e:
            logger.error(f"RAG search failed: {e}")
            logger.info("Falling back to mock search")
            return self._mock_search(query, limit)

    async def get_medicine_info(
        self,
        medicine_name: str
    ) -> Optional[Dict[str, Any]]:
        """
        Get detailed information about a specific medicine.

        Args:
            medicine_name: Name of the medicine

        Returns:
            Medicine information dictionary or None if not found
        """
        results = await self.search_medicines(medicine_name, limit=1)
        return results[0] if results else None

    def _parse_rag_response(self, answer: str, query: str, limit: int) -> List[Dict[str, Any]]:
        """
        Parsea la respuesta del RAG y la convierte al formato esperado.

        El módulo del compañero retorna texto formateado. Aquí lo estructuramos.
        """
        # Por ahora, retornamos la respuesta como un único resultado
        # Persona 2 puede mejorar esto para extraer múltiples medicamentos
        return [{
            "name": "Información de medicamento",
            "description": answer,
            "query": query,
            "source": "RAG (Qdrant + OpenAI)",
            "score": 0.9  # Placeholder
        }]

    def _mock_search(self, query: str, limit: int) -> List[Dict[str, Any]]:
        """Mock search implementation for development."""
        mock_db = {
            "aspirina": {
                "name": "Aspirina (Ácido Acetilsalicílico)",
                "active_ingredient": "Ácido acetilsalicílico 500mg",
                "therapeutic_class": "Analgésico, antipirético, antiinflamatorio",
                "indication": "Alivio sintomático del dolor leve a moderado, fiebre, inflamación",
                "dosage": "Adultos: 500-1000mg cada 4-6 horas. Máximo 4g/día",
                "contraindications": "Úlcera péptica activa, hemofilia, hipersensibilidad al ácido acetilsalicílico",
                "side_effects": "Malestar gastrointestinal, náuseas, sangrado",
                "warnings": "No administrar en niños con varicela o influenza (riesgo de Síndrome de Reye)"
            },
            "ibuprofeno": {
                "name": "Ibuprofeno",
                "active_ingredient": "Ibuprofeno 400mg",
                "therapeutic_class": "Antiinflamatorio no esteroideo (AINE)",
                "indication": "Dolor leve a moderado, inflamación, fiebre",
                "dosage": "Adultos: 400mg cada 6-8 horas. Máximo 1200mg/día sin prescripción",
                "contraindications": "Úlcera péptica, insuficiencia cardíaca grave, tercer trimestre del embarazo",
                "side_effects": "Malestar gastrointestinal, mareos, cefalea",
                "warnings": "Usar con precaución en pacientes con hipertensión o enfermedad cardiovascular"
            },
            "paracetamol": {
                "name": "Paracetamol (Acetaminofén)",
                "active_ingredient": "Paracetamol 500mg",
                "therapeutic_class": "Analgésico y antipirético",
                "indication": "Alivio del dolor leve a moderado y reducción de fiebre",
                "dosage": "Adultos: 500-1000mg cada 4-6 horas. Máximo 4g/día",
                "contraindications": "Insuficiencia hepática grave, hipersensibilidad al paracetamol",
                "side_effects": "Raros en dosis terapéuticas. Hepatotoxicidad en sobredosis",
                "warnings": "No exceder la dosis máxima diaria. Riesgo de daño hepático en alcoholismo"
            },
            "amoxicilina": {
                "name": "Amoxicilina",
                "active_ingredient": "Amoxicilina 500mg",
                "therapeutic_class": "Antibiótico betalactámico (penicilina)",
                "indication": "Infecciones bacterianas susceptibles",
                "dosage": "Adultos: 500mg cada 8 horas o según prescripción médica",
                "contraindications": "Hipersensibilidad a penicilinas",
                "side_effects": "Diarrea, náuseas, erupciones cutáneas",
                "warnings": "REQUIERE RECETA MÉDICA. No automedicarse con antibióticos"
            },
            "omeprazol": {
                "name": "Omeprazol",
                "active_ingredient": "Omeprazol 20mg",
                "therapeutic_class": "Inhibidor de la bomba de protones",
                "indication": "Úlcera péptica, reflujo gastroesofágico, esofagitis erosiva",
                "dosage": "Adultos: 20mg una vez al día, preferentemente en la mañana",
                "contraindications": "Hipersensibilidad al omeprazol",
                "side_effects": "Cefalea, diarrea, dolor abdominal, náuseas",
                "warnings": "Uso prolongado puede aumentar riesgo de fracturas óseas y deficiencia de vitamina B12"
            }
        }

        query_lower = query.lower()
        results = []

        # Simple keyword matching
        for key, medicine in mock_db.items():
            if query_lower in key or query_lower in medicine["name"].lower():
                results.append(medicine)

        # If no exact matches, return most common medicines
        if not results:
            results = list(mock_db.values())[:limit]

        return results[:limit]


# Global service instance
rag_service = RAGService()
