from pydantic import BaseModel


class PerfilBase(BaseModel):
    nome: str
    descricao: str | None = None


class PerfilCreate(PerfilBase):
    pass


class PerfilOut(PerfilBase):
    id_perfil: int

    class Config:
        from_attributes = True