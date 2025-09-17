from pydantic import BaseModel
from typing import Optional

class tipoIdBase(BaseModel):
    i_tipoId: int
    v_nombreTipoDoc: str
    
class tipoIdCreate(tipoIdBase):
    pass    

class tipoIdResponse(tipoIdBase):   
    class Config:
        from_attributes = True

class personasBase(BaseModel):
    i_id_personas: int
    v_nombre: str
    v_apellido: str
    i_id_genero: int

class personasCreate(personasBase):
    pass

class personasResponse(personasBase):
    class Config:
        from_attributes = True

class generosBase(BaseModel):
    i_id_genero: int
    v_descripcion: str

class generosCreate(generosBase):
    pass

class generosResponse(generosBase):
    class Config:
        from_attributes = True