from datetime import datetime

from pydantic import BaseModel


class SolicitacaoAcessoCreate(BaseModel):
    id_documento: int
    justificativa: str


class SolicitacaoAcessoOut(BaseModel):
    id_solicitacao: int
    id_usuario: int
    id_documento: int
    justificativa: str
    status: str
    data_solicitacao: datetime

    class Config:
        from_attributes = True


class AtualizarStatusSchema(BaseModel):
    status: str  