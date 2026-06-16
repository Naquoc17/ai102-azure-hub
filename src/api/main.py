"""
Fabrikam AI Hub — FastAPI entry point.

Routers are added incrementally as each module is implemented.
"""
from contextlib import asynccontextmanager

from fastapi import FastAPI

from src.shared.telemetry import configure_logging


@asynccontextmanager
async def lifespan(app: FastAPI):
    configure_logging()
    yield


app = FastAPI(
    title="Fabrikam AI Hub",
    description="Modular Azure AI platform — AI-102 capstone project",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health():
    return {"status": "ok", "service": "ai102-azure-hub"}


# Routers — uncomment as each module is implemented
# from src.modules.document_ingestion.router import router as doc_router
# from src.modules.knowledge_search.router import router as search_router
# from src.modules.language_intelligence.router import router as lang_router
# from src.modules.conversational_ai.router import router as conv_router
# from src.modules.generative_ai.router import router as gen_router
# from src.modules.vision_media.router import router as vision_router
# from src.modules.safety_monitoring.router import router as safety_router
#
# app.include_router(doc_router, prefix="/documents", tags=["Document Intelligence"])
# app.include_router(search_router, prefix="/search", tags=["Knowledge Search"])
# app.include_router(lang_router, prefix="/language", tags=["Language Intelligence"])
# app.include_router(conv_router, prefix="/conversational", tags=["Conversational AI"])
# app.include_router(gen_router, prefix="/generative", tags=["Generative AI"])
# app.include_router(vision_router, prefix="/vision", tags=["Vision & Media"])
# app.include_router(safety_router, prefix="/safety", tags=["Safety & Monitoring"])
