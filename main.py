from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router as app_router

app = FastAPI()

# CORS: frontend en dominio distinto
origins = [
    "http://localhost:5000",             # pruebas locales (puerto de tu servidor de frontend)
    "https://mi-frontend.web.app",       # dominio real en Firebase Hosting
    "https://mi-frontend.vercel.app",    # opcional si usas Vercel
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Endpoints API
app.include_router(app_router, prefix="/api")

@app.get("/api/health")
def health():
    return {"status": "ok", "message": "Backend en Railway funcionando"}
