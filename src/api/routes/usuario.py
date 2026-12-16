from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.auth.security import gerar_hash_senha
from src.api.models.soga_models import Usuario
from src.api.schemas.usuario import UsuarioCreate, UsuarioOut

router = APIRouter(prefix="/usuarios", tags=["Usuários"])


@router.post("/", response_model=UsuarioOut)
def criar_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),  # só logado cadastra outro
):
    if db.query(Usuario).filter(Usuario.email == usuario.email).first():
        raise HTTPException(409, "Já existe um usuário com esse email")

    novo = Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=gerar_hash_senha(usuario.senha),  # nunca salva a senha crua
        id_setor=usuario.id_setor,
        id_perfil=usuario.id_perfil,
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[UsuarioOut])
def listar_usuarios(db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    return db.query(Usuario).all()


@router.get("/{id_usuario}", response_model=UsuarioOut)
def obter_usuario(id_usuario: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    usuario = db.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(404, "Usuário não encontrado")
    return usuario


@router.put("/{id_usuario}", response_model=UsuarioOut)
def atualizar_usuario(
    id_usuario: int,
    dados: UsuarioCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    usuario = db.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(404, "Usuário não encontrado")
    usuario.nome = dados.nome
    usuario.email = dados.email
    usuario.senha_hash = gerar_hash_senha(dados.senha)
    usuario.id_setor = dados.id_setor
    usuario.id_perfil = dados.id_perfil
    db.commit()
    db.refresh(usuario)
    return usuario


@router.delete("/{id_usuario}")
def deletar_usuario(id_usuario: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    usuario = db.get(Usuario, id_usuario)
    if not usuario:
        raise HTTPException(404, "Usuário não encontrado")
    db.delete(usuario)
    db.commit()
    return {"mensagem": "Usuário removido"}