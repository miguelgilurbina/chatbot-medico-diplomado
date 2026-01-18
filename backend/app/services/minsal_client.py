import httpx
from typing import List, Optional, Dict, Any
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)


class MinsalClient:
    """Client for MINSAL API (Chilean Ministry of Health)."""

    def __init__(self):
        self.base_url = settings.MINSAL_API_BASE_URL
        self.timeout = 30.0

    async def get_pharmacies(
        self,
        comuna: Optional[str] = None,
        region: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get list of pharmacies from MINSAL API.

        Args:
            comuna: Filter by comuna (municipality)
            region: Filter by region

        Returns:
            List of pharmacy data dictionaries
        """
        try:
            url = f"{self.base_url}/getLocales.php"
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()

                # Filter by comuna/region if provided
                pharmacies = data if isinstance(data, list) else []

                if comuna:
                    pharmacies = [
                        p for p in pharmacies
                        if p.get("comuna_nombre", "").lower() == comuna.lower()
                    ]

                if region:
                    pharmacies = [
                        p for p in pharmacies
                        if p.get("region_nombre", "").lower() == region.lower()
                    ]

                logger.info(f"Retrieved {len(pharmacies)} pharmacies")
                return pharmacies

        except httpx.HTTPError as e:
            logger.error(f"Error fetching pharmacies from MINSAL: {e}")
            # Return mock data for development
            return self._get_mock_pharmacies(comuna)

        except Exception as e:
            logger.error(f"Unexpected error in get_pharmacies: {e}")
            return self._get_mock_pharmacies(comuna)

    async def get_on_duty_pharmacies(
        self,
        comuna: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        """
        Get list of on-duty pharmacies (farmacias de turno).

        Args:
            comuna: Filter by comuna (municipality)

        Returns:
            List of on-duty pharmacy data dictionaries
        """
        try:
            url = f"{self.base_url}/getLocalesTurnos.php"
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url)
                response.raise_for_status()
                data = response.json()

                pharmacies = data if isinstance(data, list) else []

                if comuna:
                    pharmacies = [
                        p for p in pharmacies
                        if p.get("comuna_nombre", "").lower() == comuna.lower()
                    ]

                logger.info(f"Retrieved {len(pharmacies)} on-duty pharmacies")
                return pharmacies

        except httpx.HTTPError as e:
            logger.error(f"Error fetching on-duty pharmacies from MINSAL: {e}")
            return self._get_mock_on_duty_pharmacies(comuna)

        except Exception as e:
            logger.error(f"Unexpected error in get_on_duty_pharmacies: {e}")
            return self._get_mock_on_duty_pharmacies(comuna)

    def _get_mock_pharmacies(self, comuna: Optional[str] = None) -> List[Dict[str, Any]]:
        """Mock pharmacy data for development/testing."""
        mock_data = [
            {
                "local_id": "1",
                "local_nombre": "Farmacia Cruz Verde",
                "local_direccion": "Av. Providencia 1234",
                "comuna_nombre": "Providencia",
                "localidad_nombre": "Santiago",
                "local_telefono": "+56 2 2222 3333",
                "local_lat": -33.4372,
                "local_lng": -70.6506,
                "funcionamiento_hora_apertura": "08:00",
                "funcionamiento_hora_cierre": "22:00"
            },
            {
                "local_id": "2",
                "local_nombre": "Farmacia Salcobrand",
                "local_direccion": "Av. Libertador Bernardo O'Higgins 567",
                "comuna_nombre": "Santiago",
                "localidad_nombre": "Santiago",
                "local_telefono": "+56 2 2333 4444",
                "local_lat": -33.4489,
                "local_lng": -70.6693,
                "funcionamiento_hora_apertura": "08:30",
                "funcionamiento_hora_cierre": "21:00"
            },
            {
                "local_id": "3",
                "local_nombre": "Farmacia Ahumada",
                "local_direccion": "Av. Las Condes 9876",
                "comuna_nombre": "Las Condes",
                "localidad_nombre": "Santiago",
                "local_telefono": "+56 2 2444 5555",
                "local_lat": -33.4167,
                "local_lng": -70.5833,
                "funcionamiento_hora_apertura": "09:00",
                "funcionamiento_hora_cierre": "20:00"
            }
        ]

        if comuna:
            return [p for p in mock_data if p["comuna_nombre"].lower() == comuna.lower()]
        return mock_data

    def _get_mock_on_duty_pharmacies(self, comuna: Optional[str] = None) -> List[Dict[str, Any]]:
        """Mock on-duty pharmacy data for development/testing."""
        mock_data = [
            {
                "local_id": "1",
                "local_nombre": "Farmacia Cruz Verde - Turno",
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
        ]

        if comuna:
            return [p for p in mock_data if p["comuna_nombre"].lower() == comuna.lower()]
        return mock_data


# Global client instance
minsal_client = MinsalClient()
