from pydantic import BaseModel


class SetorBase(BaseModel):
    nome: str
    descricao: str | None = None


class SetorCreate(SetorBase):
    pass


class SetorOut(SetorBase):
    id_setor: int

    class Config:
        from_attributes = True