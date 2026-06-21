from sqlalchemy import Column, Integer, String  
from database import Base  

class tipoId(Base):  
    __tablename__ = "tipoId"
    i_idTipoId = Column(Integer, primary_key=True, index=True), 
    v_nombreTipoDoc = Column(String(100), nullable=False)    

class personas(Base):  
    __tablename__ = "personas"
    i_id_personas = Column(Integer, primary_key=True, index=True), 
    v_nombre = Column(String(30), nullable=False),
    v_apellido = Column(String(30), nullable=False),
    i_id_genero = Column(Integer, nullable=False)

class generos(Base):  
    __tablename__ = "generos"
    i_id_genero = Column(Integer, primary_key=True, index=True), 
    v_descripcion = Column(String(30), nullable=False)