from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.auth.security import gerar_hash_senha
from src.api.models.soga_models import Usuario, Setor, Perfil
from src.api.schemas.usuario import UsuarioCreate, UsuarioOut

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

def validar_foreign_keys(db: Session, id_setor: int, id_perfil: int):
    if not db.get(Setor, id_setor):
        raise HTTPException(400, f"Setor com id {id_setor} não existe")
    if not db.get(Perfil, id_perfil):
        raise HTTPException(400, f"Perfil com id {id_perfil} não existe")

@router.post("/", response_model=UsuarioOut)
def criar_usuario(
    usuario: UsuarioCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    if db.query(Usuario).filter(Usuario.email == usuario.email).first():
        raise HTTPException(409, "Já existe um usuário com esse email")
    
    validar_foreign_keys(db, usuario.id_setor, usuario.id_perfil)

    novo = Usuario(
        nome=usuario.nome,
        email=usuario.email,
        senha_hash=gerar_hash_senha(usuario.senha),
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

    validar_foreign_keys(db, usuario.id_setor, usuario.id_perfil)
    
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