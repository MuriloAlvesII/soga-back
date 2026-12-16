from pydantic import BaseModel


class RelacaoDocumentoBase(BaseModel):
    id_documento_origem: int
    id_documento_destino: int
    tipo_relacao: str


class RelacaoDocumentoCreate(RelacaoDocumentoBase):
    pass


class RelacaoDocumentoOut(RelacaoDocumentoBase):
    id_relacao_documento: int

    class Config:
        from_attributes = True