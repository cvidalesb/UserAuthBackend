from sqlalchemy import Column, Integer, String
from app.database import Base

class Formulario(Base):
    __tablename__ = "formularios"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(String, index=True)
    nombre = Column(String)
    mensaje = Column(String)
