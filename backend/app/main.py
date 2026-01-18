from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse
import logging

from app.core.config import settings
from app.api.routes import health, chat, pharmacies, medicines

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="""
    # ChatBot Médico API

    API para un chatbot médico que proporciona:
    - 🏥 Búsqueda de farmacias de turno (MINSAL API)
    - 💊 Información sobre medicamentos (RAG sobre vademécum)
    - 💬 Conversaciones contextuales con historial

    **Importante:** Este sistema NO proporciona recomendaciones médicas.
    Siempre consulte con un profesional de la salud.

    ## Autenticación
    No requiere autenticación para desarrollo. En producción, se implementará
    autenticación basada en API keys o JWT.

    ## Rate Limiting
    No implementado en versión de desarrollo.
    """,
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url=f"{settings.API_V1_STR}/openapi.json"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.BACKEND_CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(health.router, prefix=settings.API_V1_STR)
app.include_router(chat.router, prefix=settings.API_V1_STR)
app.include_router(pharmacies.router, prefix=settings.API_V1_STR)
app.include_router(medicines.router, prefix=settings.API_V1_STR)


@app.get("/", include_in_schema=False)
async def root():
    """Redirect root to API documentation."""
    return RedirectResponse(url="/docs")


@app.on_event("startup")
async def startup_event():
    """Application startup event."""
    logger.info(f"Starting {settings.PROJECT_NAME} v{settings.VERSION}")
    logger.info(f"Environment: {settings.ENVIRONMENT}")
    logger.info(f"Debug mode: {settings.DEBUG}")
    logger.info("API documentation available at /docs")


@app.on_event("shutdown")
async def shutdown_event():
    """Application shutdown event."""
    logger.info(f"Shutting down {settings.PROJECT_NAME}")


# LangServe integration (will be added when LangGraph agent is ready)
# from langserve import add_routes
# from app.services.agent_service import build_agent
#
# # Add LangGraph agent as a LangServe endpoint
# agent = build_agent()
# add_routes(
#     app,
#     agent,
#     path="/agent",
#     enabled_endpoints=["invoke", "stream"]
# )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
