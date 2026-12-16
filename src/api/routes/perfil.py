from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Perfil, Usuario
from src.api.schemas.perfil import PerfilCreate, PerfilOut

router = APIRouter(prefix="/perfis", tags=["Perfis"])


@router.post("/", response_model=PerfilOut)
def criar_perfil(perfil: PerfilCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    novo = Perfil(**perfil.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[PerfilOut])
def listar_perfis(db: Session = Depends(get_db)):
    return db.query(Perfil).all()


@router.get("/{id_perfil}", response_model=PerfilOut)
def obter_perfil(id_perfil: int, db: Session = Depends(get_db)):
    perfil = db.get(Perfil, id_perfil)
    if not perfil:
        raise HTTPException(404, "Perfil não encontrado")
    return perfil


@router.put("/{id_perfil}", response_model=PerfilOut)
def atualizar_perfil(id_perfil: int, dados: PerfilCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    perfil = db.get(Perfil, id_perfil)
    if not perfil:
        raise HTTPException(404, "Perfil não encontrado")
    perfil.nome = dados.nome
    perfil.descricao = dados.descricao
    db.commit()
    db.refresh(perfil)
    return perfil


@router.delete("/{id_perfil}")
def deletar_perfil(id_perfil: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    perfil = db.get(Perfil, id_perfil)
    if not perfil:
        raise HTTPException(404, "Perfil não encontrado")
    db.delete(perfil)
    db.commit()
    return {"mensagem": "Perfil removido"}