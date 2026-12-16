from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Documento, RelacaoDocumento, Usuario
from src.api.schemas.relacao_documento import RelacaoDocumentoCreate, RelacaoDocumentoOut

router = APIRouter(prefix="/relacoes-documento", tags=["Relações entre Documentos"])


def validar_relacao(db: Session, dados: RelacaoDocumentoCreate):
    if dados.id_documento_origem == dados.id_documento_destino:
        raise HTTPException(400, "Um documento não pode se relacionar com ele mesmo")

    if not db.get(Documento, dados.id_documento_origem):
        raise HTTPException(400, f"Documento de origem com id {dados.id_documento_origem} não existe")

    if not db.get(Documento, dados.id_documento_destino):
        raise HTTPException(400, f"Documento de destino com id {dados.id_documento_destino} não existe")

    ja_existe = (
        db.query(RelacaoDocumento)
        .filter(
            RelacaoDocumento.id_documento_origem == dados.id_documento_origem,
            RelacaoDocumento.id_documento_destino == dados.id_documento_destino,
            RelacaoDocumento.tipo_relacao == dados.tipo_relacao,
        )
        .first()
    )
    if ja_existe:
        raise HTTPException(409, "Essa relação entre esses dois documentos já existe")


@router.post("/", response_model=RelacaoDocumentoOut)
def criar_relacao(
    dados: RelacaoDocumentoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    validar_relacao(db, dados)

    nova = RelacaoDocumento(**dados.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=list[RelacaoDocumentoOut])
def listar_relacoes(db: Session = Depends(get_db)):
    return db.query(RelacaoDocumento).all()


@router.get("/{id_relacao_documento}", response_model=RelacaoDocumentoOut)
def obter_relacao(id_relacao_documento: int, db: Session = Depends(get_db)):
    relacao = db.get(RelacaoDocumento, id_relacao_documento)
    if not relacao:
        raise HTTPException(404, "Relação não encontrada")
    return relacao


@router.delete("/{id_relacao_documento}")
def deletar_relacao(
    id_relacao_documento: int,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    relacao = db.get(RelacaoDocumento, id_relacao_documento)
    if not relacao:
        raise HTTPException(404, "Relação não encontrada")
    db.delete(relacao)
    db.commit()
    return {"mensagem": "Relação removida"}