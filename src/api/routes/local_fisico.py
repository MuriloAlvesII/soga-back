from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import LocalFisico, Usuario
from src.api.schemas.local_fisico import LocalFisicoCreate, LocalFisicoOut

router = APIRouter(prefix="/locais", tags=["Locais Físicos"])


@router.post("/", response_model=LocalFisicoOut)
def criar_local(local: LocalFisicoCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    novo = LocalFisico(**local.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[LocalFisicoOut])
def listar_locais(db: Session = Depends(get_db)):
    return db.query(LocalFisico).all()


@router.get("/{id_local}", response_model=LocalFisicoOut)
def obter_local(id_local: int, db: Session = Depends(get_db)):
    local = db.get(LocalFisico, id_local)
    if not local:
        raise HTTPException(404, "Local não encontrado")
    return local


@router.put("/{id_local}", response_model=LocalFisicoOut)
def atualizar_local(id_local: int, dados: LocalFisicoCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    local = db.get(LocalFisico, id_local)
    if not local:
        raise HTTPException(404, "Local não encontrado")
    local.sala = dados.sala
    local.estante = dados.estante
    local.caixa = dados.caixa
    local.pasta = dados.pasta
    db.commit()
    db.refresh(local)
    return local


@router.delete("/{id_local}")
def deletar_local(id_local: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    local = db.get(LocalFisico, id_local)
    if not local:
        raise HTTPException(404, "Local não encontrado")
    db.delete(local)
    db.commit()
    return {"mensagem": "Local removido"}