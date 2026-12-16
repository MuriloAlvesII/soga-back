from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Categoria, Usuario
from src.api.schemas.categoria import CategoriaCreate, CategoriaOut

router = APIRouter(prefix="/categorias", tags=["Categorias"])


@router.post("/", response_model=CategoriaOut)
def criar_categoria(categoria: CategoriaCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    nova = Categoria(**categoria.model_dump())
    db.add(nova)
    db.commit()
    db.refresh(nova)
    return nova


@router.get("/", response_model=list[CategoriaOut])
def listar_categorias(db: Session = Depends(get_db)):
    return db.query(Categoria).all()


@router.get("/{id_categoria}", response_model=CategoriaOut)
def obter_categoria(id_categoria: int, db: Session = Depends(get_db)):
    categoria = db.get(Categoria, id_categoria)
    if not categoria:
        raise HTTPException(404, "Categoria não encontrada")
    return categoria


@router.put("/{id_categoria}", response_model=CategoriaOut)
def atualizar_categoria(id_categoria: int, dados: CategoriaCreate, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    categoria = db.get(Categoria, id_categoria)
    if not categoria:
        raise HTTPException(404, "Categoria não encontrada")
    categoria.nome = dados.nome
    categoria.descricao = dados.descricao
    db.commit()
    db.refresh(categoria)
    return categoria


@router.delete("/{id_categoria}")
def deletar_categoria(id_categoria: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    categoria = db.get(Categoria, id_categoria)
    if not categoria:
        raise HTTPException(404, "Categoria não encontrada")
    db.delete(categoria)
    db.commit()
    return {"mensagem": "Categoria removida"}