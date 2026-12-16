from datetime import datetime

from pydantic import BaseModel


class HistoricoAcaoBase(BaseModel):
    id_usuario: int
    id_documento: int
    tipo_acao: str
    descricao: str | None = None


class HistoricoAcaoCreate(HistoricoAcaoBase):
    pass


class HistoricoAcaoOut(HistoricoAcaoBase):
    id_historico: int
    data_acao: datetime

    class Config:
        from_attributes = True