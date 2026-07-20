from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = BASE_DIR / "templates"

app = FastAPI(title="PowerFit Gym API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=TEMPLATES_DIR), name="static")

CLASES = [
    {
        "id": 1,
        "nombre": "Spinning",
        "descripcion": "45 min de alta intensidad",
        "categoria": "Cardio",
        "precio": 8000,
        "disponible": True,
    },
    {
        "id": 2,
        "nombre": "Zumba",
        "descripcion": "Baile fitness y energía",
        "categoria": "Cardio",
        "precio": 7000,
        "disponible": True,
    },
    {
        "id": 3,
        "nombre": "CrossFit",
        "descripcion": "Entrenamiento funcional",
        "categoria": "Fuerza",
        "precio": 10000,
        "disponible": True,
    },
    {
        "id": 4,
        "nombre": "Yoga",
        "descripcion": "Flexibilidad y relajación",
        "categoria": "Bienestar",
        "precio": 7500,
        "disponible": True,
    },
    {
        "id": 5,
        "nombre": "Musculación",
        "descripcion": "Sala de pesas y fuerza",
        "categoria": "Fuerza",
        "precio": 6000,
        "disponible": False,
    },
]


@app.get("/", response_class=HTMLResponse)
def inicio():
    html_path = TEMPLATES_DIR / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))


@app.get("/api/clases")
def listar():
    return {"total": len(CLASES), "clases": CLASES}


@app.get("/api/clases/{item_id}")
def obtener(item_id: int):
    for clase in CLASES:
        if clase["id"] == item_id:
            return clase
    raise HTTPException(status_code=404, detail="No encontrado")
