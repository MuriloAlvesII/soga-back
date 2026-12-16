from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import ArquivoDigital, Documento, Usuario
from src.api.schemas.arquivo_digital import ArquivoDigitalCreate, ArquivoDigitalOut

router = APIRouter(prefix="/arquivos", tags=["Arquivos Digitais"])


@router.post("/", response_model=ArquivoDigitalOut)
def criar_arquivo(
    dados: ArquivoDigitalCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    if not db.get(Documento, dados.id_documento):
        raise HTTPException(400, f"Documento com id {dados.id_documento} não existe")

    novo = ArquivoDigital(**dados.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[ArquivoDigitalOut])
def listar_arquivos(db: Session = Depends(get_db)):
    return db.query(ArquivoDigital).all()


@router.get("/{id_arquivo}", response_model=ArquivoDigitalOut)
def obter_arquivo(id_arquivo: int, db: Session = Depends(get_db)):
    arquivo = db.get(ArquivoDigital, id_arquivo)
    if not arquivo:
        raise HTTPException(404, "Arquivo não encontrado")
    return arquivo


@router.put("/{id_arquivo}", response_model=ArquivoDigitalOut)
def atualizar_arquivo(
    id_arquivo: int,
    dados: ArquivoDigitalCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    arquivo = db.get(ArquivoDigital, id_arquivo)
    if not arquivo:
        raise HTTPException(404, "Arquivo não encontrado")

    if not db.get(Documento, dados.id_documento):
        raise HTTPException(400, f"Documento com id {dados.id_documento} não existe")

    for campo, valor in dados.model_dump().items():
        setattr(arquivo, campo, valor)

    db.commit()
    db.refresh(arquivo)
    return arquivo


@router.delete("/{id_arquivo}")
def deletar_arquivo(
    id_arquivo: int,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    arquivo = db.get(ArquivoDigital, id_arquivo)
    if not arquivo:
        raise HTTPException(404, "Arquivo não encontrado")
    db.delete(arquivo)
    db.commit()
    return {"mensagem": "Arquivo removido"}