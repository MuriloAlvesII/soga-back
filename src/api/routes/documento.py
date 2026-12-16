from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import (
    Categoria,
    Documento,
    LocalFisico,
    Perfil,
    Setor,
    Usuario,
)
from src.api.schemas.documento import DocumentoCreate, DocumentoOut

router = APIRouter(prefix="/documentos", tags=["Documentos"])


def validar_foreign_keys(db: Session, dados: DocumentoCreate):
    """Confere se cada FK enviada existe de verdade no banco, antes de tentar salvar.
    Sem isso, um ID inválido só ia estourar um erro feio de banco (500) lá na hora do commit."""
    if not db.get(Setor, dados.id_setor):
        raise HTTPException(400, f"Setor com id {dados.id_setor} não existe")
    if not db.get(Perfil, dados.id_perfil):
        raise HTTPException(400, f"Perfil com id {dados.id_perfil} não existe")
    if not db.get(Categoria, dados.id_categoria):
        raise HTTPException(400, f"Categoria com id {dados.id_categoria} não existe")
    if dados.id_local is not None and not db.get(LocalFisico, dados.id_local):
        raise HTTPException(400, f"Local com id {dados.id_local} não existe")


@router.post("/", response_model=DocumentoOut)
def criar_documento(
    dados: DocumentoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    validar_foreign_keys(db, dados)

    novo = Documento(
        **dados.model_dump(),
        id_usuario_cadastrado=usuario_atual.id_usuario, 
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[DocumentoOut])
def listar_documentos(db: Session = Depends(get_db)):
    return db.query(Documento).all()


@router.get("/{id_documento}", response_model=DocumentoOut)
def obter_documento(id_documento: int, db: Session = Depends(get_db)):
    documento = db.get(Documento, id_documento)
    if not documento:
        raise HTTPException(404, "Documento não encontrado")
    return documento


@router.put("/{id_documento}", response_model=DocumentoOut)
def atualizar_documento(
    id_documento: int,
    dados: DocumentoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    documento = db.get(Documento, id_documento)
    if not documento:
        raise HTTPException(404, "Documento não encontrado")

    validar_foreign_keys(db, dados)

    for campo, valor in dados.model_dump().items():
        setattr(documento, campo, valor)

    db.commit()
    db.refresh(documento)
    return documento


@router.delete("/{id_documento}")
def deletar_documento(
    id_documento: int,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    documento = db.get(Documento, id_documento)
    if not documento:
        raise HTTPException(404, "Documento não encontrado")
    db.delete(documento)  
    db.commit()
    return {"mensagem": "Documento removido"}