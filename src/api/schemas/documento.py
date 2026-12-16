from pydantic import BaseModel


class DocumentoBase(BaseModel):
    codigo: str
    nome: str
    assunto: str
    descricao: str | None = None
    tipo: str
    ano: int
    nivel_acesso: str = "PUBLICO"
    status: str = "ATIVO"
    id_setor: int
    id_perfil: int
    id_local: int | None = None
    id_categoria: int


class DocumentoCreate(DocumentoBase):
    pass


class DocumentoOut(DocumentoBase):
    id_documento: int
    id_usuario_cadastrado: int

    class Config:
        from_attributes = True