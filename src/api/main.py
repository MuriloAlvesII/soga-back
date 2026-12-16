from fastapi import FastAPI

from src.api.routes import setor, auth, perfil, categoria

app = FastAPI(title="SOGA API")

app.include_router(auth.router)
app.include_router(setor.router)
app.include_router(perfil.router)
app.include_router(categoria.router)


@app.get("/")
def raiz():
    return {"status": "API do SOGA no ar"}