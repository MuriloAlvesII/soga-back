from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Documento, PermissaoAcesso, SolicitacaoAcesso, Usuario
from src.api.schemas.solicitacao_acesso import (
    AtualizarStatusSchema,
    SolicitacaoAcessoCreate,
    SolicitacaoAcessoOut,
)

router = APIRouter(prefix="/solicitacoes", tags=["Solicitações de Acesso"])

STATUS_VALIDOS = {"PENDENTE", "APROVADA", "REJEITADA"}


@router.post("/", response_model=SolicitacaoAcessoOut)
def criar_solicitacao(
    dados: SolicitacaoAcessoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    if not db.get(Documento, dados.id_documento):
        raise HTTPException(400, f"Documento com id {dados.id_documento} não existe")

    nova = SolicitacaoAcesso(
        id_usuario=usuario_atual.id_usuario,
        id_documento=dados.id_documento,
        justificativa=dados.justificativa,
    )
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=list[SolicitacaoAcessoOut])
def listar_solicitacoes(db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    return db.query(SolicitacaoAcesso).all()


@router.get("/{id_solicitacao}", response_model=SolicitacaoAcessoOut)
def obter_solicitacao(id_solicitacao: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    solicitacao = db.get(SolicitacaoAcesso, id_solicitacao)
    if not solicitacao:
        raise HTTPException(404, "Solicitação não encontrada")
    return solicitacao


@router.put("/{id_solicitacao}/status", response_model=SolicitacaoAcessoOut)
def atualizar_status(
    id_solicitacao: int,
    dados: AtualizarStatusSchema,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    solicitacao = db.get(SolicitacaoAcesso, id_solicitacao)
    if not solicitacao:
        raise HTTPException(404, "Solicitação não encontrada")

    if dados.status not in STATUS_VALIDOS:
        raise HTTPException(400, f"Status inválido. Use um destes: {', '.join(STATUS_VALIDOS)}")

    solicitacao.status = dados.status

    if dados.status == "APROVADA":
        permissao = (
            db.query(PermissaoAcesso)
            .filter(
                PermissaoAcesso.id_usuario == solicitacao.id_usuario,
                PermissaoAcesso.id_documento == solicitacao.id_documento,
            )
            .first()
        )
        if permissao:
            permissao.visualizar = True
        else:
            db.add(PermissaoAcesso(
                id_usuario=solicitacao.id_usuario,
                id_documento=solicitacao.id_documento,
                visualizar=True,
            ))

    db.commit()
    db.refresh(solicitacao)
    return solicitacao


@router.delete("/{id_solicitacao}")
def deletar_solicitacao(
    id_solicitacao: int,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    solicitacao = db.get(SolicitacaoAcesso, id_solicitacao)
    if not solicitacao:
        raise HTTPException(404, "Solicitação não encontrada")
    db.delete(solicitacao)
    db.commit()
    return {"mensagem": "Solicitação removida"}