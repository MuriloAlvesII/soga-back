from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Documento, PermissaoAcesso, Usuario
from src.api.schemas.permissao_acesso import PermissaoAcessoCreate, PermissaoAcessoOut

router = APIRouter(prefix="/permissoes", tags=["Permissões de Acesso"])


def validar_permissao(db: Session, dados: PermissaoAcessoCreate, ignorar_id: int | None = None):
    if not db.get(Usuario, dados.id_usuario):
        raise HTTPException(400, f"Usuário com id {dados.id_usuario} não existe")
    if not db.get(Documento, dados.id_documento):
        raise HTTPException(400, f"Documento com id {dados.id_documento} não existe")

    consulta = db.query(PermissaoAcesso).filter(
        PermissaoAcesso.id_usuario == dados.id_usuario,
        PermissaoAcesso.id_documento == dados.id_documento,
    )
    if ignorar_id is not None:
        consulta = consulta.filter(PermissaoAcesso.id_permissao != ignorar_id)
    if consulta.first():
        raise HTTPException(409, "Esse usuário já tem uma permissão cadastrada para esse documento")


@router.post("/", response_model=PermissaoAcessoOut)
def criar_permissao(
    dados: PermissaoAcessoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    validar_permissao(db, dados)

    nova = PermissaoAcesso(**dados.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=list[PermissaoAcessoOut])
def listar_permissoes(db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    return db.query(PermissaoAcesso).all()


@router.get("/{id_permissao}", response_model=PermissaoAcessoOut)
def obter_permissao(id_permissao: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    permissao = db.get(PermissaoAcesso, id_permissao)
    if not permissao:
        raise HTTPException(404, "Permissão não encontrada")
    return permissao


@router.put("/{id_permissao}", response_model=PermissaoAcessoOut)
def atualizar_permissao(
    id_permissao: int,
    dados: PermissaoAcessoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    permissao = db.get(PermissaoAcesso, id_permissao)
    if not permissao:
        raise HTTPException(404, "Permissão não encontrada")

    validar_permissao(db, dados, ignorar_id=id_permissao)

    for campo, valor in dados.model_dump().items():
        setattr(permissao, campo, valor)

    db.commit()
    db.refresh(permissao)
    return permissao


@router.delete("/{id_permissao}")
def deletar_permissao(
    id_permissao: int,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    permissao = db.get(PermissaoAcesso, id_permissao)
    if not permissao:
        raise HTTPException(404, "Permissão não encontrada")
    db.delete(permissao)
    db.commit()
    return {"mensagem": "Permissão removida"}