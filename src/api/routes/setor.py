from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Setor, Usuario
from src.api.schemas.setor import SetorCreate, SetorOut

router = APIRouter(prefix="/setores", tags=["Setores"])


@router.post("/", response_model=SetorOut)
def criar_setor(setor: SetorCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    novo = Setor(**setor.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[SetorOut])
def listar_setores(db: Session = Depends(get_db)):
    return db.query(Setor).all()


@router.get("/{id_setor}", response_model=SetorOut)
def obter_setor(id_setor: int, db: Session = Depends(get_db)):
    setor = db.get(Setor, id_setor)
    if not setor:
        raise HTTPException(404, "Setor não encontrado")
    return setor


@router.put("/{id_setor}", response_model=SetorOut)
def atualizar_setor(id_setor: int, dados: SetorCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    setor = db.get(Setor, id_setor)
    if not setor:
        raise HTTPException(404, "Setor não encontrado")
    setor.nome = dados.nome
    setor.descricao = dados.descricao
    db.commit()
    db.refresh(setor)
    return setor


@router.delete("/{id_setor}")
def deletar_setor(id_setor: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    setor = db.get(Setor, id_setor)
    if not setor:
        raise HTTPException(404, "Setor não encontrado")
    db.delete(setor)
    db.commit()
    return {"mensagem": "Setor removido"}