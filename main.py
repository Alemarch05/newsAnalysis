from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database.database import init_db, insert_datos_prueba
from routes.register_routes import router as registros_router
import uvicorn

app = FastAPI(
    title="API Monitoreo Agroindustrial",
    description="API para clasificación y análisis de "
    "noticias agroindustriales",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(registros_router, prefix="/api/v1")


@app.on_event("startup")
async def startup_event():
    init_db()
    insert_datos_prueba()


@app.get("/")
async def root():
    return {
        "message": "API de Monitoreo Agroindustrial",
        "status": "activo",
        "endpoints": {
            "registros": "/api/v1/registros",
            "registro_especifico": "/api/v1/registros/{id}"
        }
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "agro-monitoring-api"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)