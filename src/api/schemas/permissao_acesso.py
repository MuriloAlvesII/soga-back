from pydantic import BaseModel


class PermissaoAcessoBase(BaseModel):
    id_usuario: int
    id_documento: int
    visualizar: bool = True
    editar: bool = False
    excluir: bool = False


class PermissaoAcessoCreate(PermissaoAcessoBase):
    pass


class PermissaoAcessoOut(PermissaoAcessoBase):
    id_permissao: int

    class Config:
        from_attributes = True