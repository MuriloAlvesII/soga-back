from pydantic import BaseModel


class UsuarioBase(BaseModel):
    nome: str
    email: str
    id_setor: int
    id_perfil: int


class UsuarioCreate(UsuarioBase):
    senha: str  


class UsuarioOut(UsuarioBase):
    id_usuario: int
    ativo: bool

    class Config:
        from_attributes = True