# Script para rodar uma única vez, só para ter um usuário de teste no banco.

from src.api.database import SessionLocal
from src.api.models.soga_models import Setor, Perfil, Usuario
from src.auth.security import gerar_hash_senha

db = SessionLocal()

# 1. Garante que existe pelo menos um Setor
setor = db.query(Setor).filter(Setor.nome == "TI").first()
if setor is None:
    setor = Setor(nome="TI", descricao="Setor de Tecnologia")
    db.add(setor)
    db.commit()
    db.refresh(setor)

# 2. Garante que existe pelo menos um Perfil
perfil = db.query(Perfil).filter(Perfil.nome == "Administrador").first()
if perfil is None:
    perfil = Perfil(nome="Administrador", descricao="Acesso total ao sistema")
    db.add(perfil)
    db.commit()
    db.refresh(perfil)

# 3. Cria o usuário de teste
usuario = db.query(Usuario).filter(Usuario.email == "admin@soga.com").first()
if usuario is None:
    usuario = Usuario(
        nome="Administrador",
        email="admin@soga.com",
        senha_hash=gerar_hash_senha("123456"),
        id_setor=setor.id_setor,
        id_perfil=perfil.id_perfil,
    )
    db.add(usuario)
    db.commit()
    print("Usuário criado! email: admin@soga.com / senha: 123456")
else:
    print("Esse usuário já existe, nada foi feito.")

db.close()