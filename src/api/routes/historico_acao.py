from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from src.api.database import get_db
from src.auth.dependencies import obter_usuario_atual
from src.api.models.soga_models import Documento, HistoricoAcao, Usuario
from src.api.schemas.historico_acao import HistoricoAcaoCreate, HistoricoAcaoOut

router = APIRouter(prefix="/historico", tags=["Histórico de Ações"])


@router.post("/", response_model=HistoricoAcaoOut)
def criar_registro(
    dados: HistoricoAcaoCreate,
    db: Session = Depends(get_db),
    usuario_atual: Usuario = Depends(obter_usuario_atual),
):
    if not db.get(Usuario, dados.id_usuario):
        raise HTTPException(400, f"Usuário com id {dados.id_usuario} não existe")
    if not db.get(Documento, dados.id_documento):
        raise HTTPException(400, f"Documento com id {dados.id_documento} não existe")

    novo = HistoricoAcao(**dados.model_dump())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/", response_model=list[HistoricoAcaoOut])
def listar_registros(db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    return db.query(HistoricoAcao).all()


@router.get("/{id_historico}", response_model=HistoricoAcaoOut)
def obter_registro(id_historico: int, db: Session = Depends(get_db), usuario_atual: Usuario = Depends(obter_usuario_atual)):
    registro = db.get(HistoricoAcao, id_historico)
    if not registro:
        raise HTTPException(404, "Registro não encontrado")
    return registro