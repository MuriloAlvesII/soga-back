from sqlalchemy import inspect
from src.database import Base, engine
import src.models  # noqa: F401


Base.metadata.create_all(bind=engine)

tabelas = inspect(engine).get_table_names()
print(f"Total de tabelas criadas: {len(tabelas)}")
for tabela in tabelas:
    print(f" - {tabela}")