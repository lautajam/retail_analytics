from fastapi import FastAPI
from app.routers import health

app = FastAPI(title="Retail Analytics")

# Incluir routers
app.include_router(health.router, prefix="/health", tags=["Health Check"])
