from fastapi import APIRouter, Query, HTTPException
from typing import Optional
from app.api.models import PharmacySearchResponse, PharmacyInfo
from app.services.minsal_client import minsal_client
import logging

logger = logging.getLogger(__name__)

router = APIRouter()


@router.get("/pharmacies", response_model=PharmacySearchResponse, tags=["Pharmacies"])
async def search_pharmacies(
    comuna: Optional[str] = Query(None, description="Filter by comuna (municipality)"),
    region: Optional[str] = Query(None, description="Filter by region"),
    on_duty: bool = Query(False, description="Only show on-duty pharmacies")
):
    """
    Search for pharmacies using MINSAL API.

    Query parameters:
    - **comuna**: Filter by comuna (e.g., "Providencia", "Santiago")
    - **region**: Filter by region (e.g., "Metropolitana")
    - **on_duty**: If true, only return pharmacies currently on duty

    Returns:
        List of pharmacies matching the criteria

    Example:
        ```
        GET /api/v1/pharmacies?comuna=Providencia&on_duty=true
        ```
    """
    try:
        logger.info(f"Pharmacy search: comuna={comuna}, region={region}, on_duty={on_duty}")

        if on_duty:
            pharmacies_data = await minsal_client.get_on_duty_pharmacies(comuna)
        else:
            pharmacies_data = await minsal_client.get_pharmacies(comuna, region)

        # Convert to Pydantic models
        pharmacies = [PharmacyInfo(**p) for p in pharmacies_data]

        return PharmacySearchResponse(
            pharmacies=pharmacies,
            total=len(pharmacies),
            comuna=comuna,
            region=region
        )

    except Exception as e:
        logger.error(f"Error searching pharmacies: {e}", exc_info=True)
        raise HTTPException(
            status_code=500,
            detail=f"Error searching pharmacies: {str(e)}"
        )
