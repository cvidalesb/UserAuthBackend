from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db, Base, engine
from app.models import Formulario
from app.schemas import FormularioCreate
from app.auth import verify_firebase_token

router = APIRouter()

# Crear tablas si no existen
Base.metadata.create_all(bind=engine)

@router.post("/submit-form")
def submit_form(
    form: FormularioCreate,
    db: Session = Depends(get_db),
    decoded_token: dict = Depends(verify_firebase_token)
):
    user_id = decoded_token["uid"]
    nuevo = Formulario(user_id=user_id, nombre=form.nombre, mensaje=form.mensaje)
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return {"status": "success", "id": nuevo.id, "user": decoded_token.get("email", user_id)}

@router.get("/my-data")
def get_my_data(
    db: Session = Depends(get_db),
    decoded_token: dict = Depends(verify_firebase_token)
):
    user_id = decoded_token["uid"]
    data = db.query(Formulario).filter(Formulario.user_id == user_id).all()
    return [{"id": d.id, "nombre": d.nombre, "mensaje": d.mensaje} for d in data]
