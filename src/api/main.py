from fastapi import FastAPI

from src.api.routes import setor, auth

app = FastAPI(title="SOGA API")

app.include_router(auth.router)
app.include_router(setor.router)


@app.get("/")
def raiz():
    return {"status": "API do SOGA no ar"}