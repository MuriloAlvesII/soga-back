from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from src.auth.security import criar_token_acesso, verificar_senha
from src.api.database import get_db
from src.api.models.soga_models import Usuario

router = APIRouter(prefix="/auth", tags=["Autenticação"])


@router.post("/login")
def login(
    form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)
):
    usuario = db.query(Usuario).filter(Usuario.email == form_data.username).first()
    if not usuario or not verificar_senha(form_data.password, usuario.senha_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou senha incorretos",
        )
    token = criar_token_acesso({"sub": usuario.email})
    return {"access_token": token, "token_type": "bearer"}