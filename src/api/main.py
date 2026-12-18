from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from sqlalchemy.exc import IntegrityError

from src.api.routes import setor, auth, perfil, categoria, local_fisico, usuario, documento, arquivo_digital, relacao_documento, historico_acao, permissao_acesso, solicitacao_acesso

app = FastAPI(title="SOGA API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.exception_handler(IntegrityError)
def tratar_integrity_error(request: Request, exc: IntegrityError):
    return JSONResponse(
        status_code=409,
        content={"detail": "Operação viola uma restrição do banco (registro duplicado ou em uso por outro registro)."},
    )


app.include_router(auth.router)
app.include_router(setor.router)
app.include_router(perfil.router)
app.include_router(categoria.router)
app.include_router(local_fisico.router)
app.include_router(usuario.router)
app.include_router(documento.router)
app.include_router(arquivo_digital.router)
app.include_router(relacao_documento.router)
app.include_router(historico_acao.router)
app.include_router(permissao_acesso.router)
app.include_router(solicitacao_acesso.router)


@app.get("/")
def raiz():
    return {"status": "API do SOGA no ar"}