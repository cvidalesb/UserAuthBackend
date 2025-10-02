from pydantic import BaseModel

class FormularioCreate(BaseModel):
    nombre: str
    mensaje: str
