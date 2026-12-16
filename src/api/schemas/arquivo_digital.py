from datetime import datetime

from pydantic import BaseModel


class ArquivoDigitalBase(BaseModel):
    nome_arquivo: str
    caminho: str
    formato: str
    id_documento: int


class ArquivoDigitalCreate(ArquivoDigitalBase):
    pass


class ArquivoDigitalOut(ArquivoDigitalBase):
    id_arquivo: int
    data_envio: datetime

    class Config:
        from_attributes = True