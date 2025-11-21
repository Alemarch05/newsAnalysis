from pydantic import BaseModel


class RegisterBase(BaseModel):
    titular_noticia: str
    cuerpo_texto: str
    fecha_publicacion: str
    fuente: str
    sentimiento: str


class RegisterCreate(RegisterBase):
    pass


class Register(RegisterBase):
    id: int
    
    class Config:
        from_attributes = True