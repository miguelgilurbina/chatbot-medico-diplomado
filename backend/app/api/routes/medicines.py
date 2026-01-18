from fastapi import APIRouter, Query, HTTPException
from app.api.models import MedicineSearchResponse, MedicineInfo
from app.services.rag_service import rag_service
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/medicines/search", response_model=MedicineSearchResponse, tags=["Medicines"])
async def search_medicines(
    query: str = Query(..., min_length=2, description="Search query for medicine name"),
    limit: int = Query(5, ge=1, le=20, description="Maximum number of results")
):
    """
    Search for medicines in the vademecum using RAG.

    Query parameters:
    - **query**: Medicine name or search term (e.g., "aspirina", "ibuprofeno")
    - **limit**: Maximum number of results to return (1-20, default 5)

    Returns:
        List of medicines matching the search query with detailed information

    Example:
        ```
        GET /api/v1/medicines/search?query=aspirina&limit=3
        ```

    **Important:** This endpoint provides general information only.
    Always consult a healthcare professional for medical advice.
    """
    try:
        logger.info(f"Medicine search: query={query}, limit={limit}")

        medicines_data = await rag_service.search_medicines(query, limit)

        # Convert to Pydantic models
        medicines = [MedicineInfo(**m) for m in medicines_data]

        return MedicineSearchResponse(
            medicines=medicines,
            total=len(medicines),
            query=query
        )

    except Exception as e:
        logger.error(f"Error searching medicines: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error searching medicines: {str(e)}"
        )
