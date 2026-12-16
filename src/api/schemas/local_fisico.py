from pydantic import BaseModel


class LocalFisicoBase(BaseModel):
    sala: str
    estante: str | None = None
    caixa: str | None = None
    pasta: str | None = None


class LocalFisicoCreate(LocalFisicoBase):
    pass


class LocalFisicoOut(LocalFisicoBase):
    id_local: int

    class Config:
        from_attributes = True