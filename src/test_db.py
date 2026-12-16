from sqlalchemy import inspect
from src.api.database import Base, engine
import src.api.models  


Base.metadata.create_all(bind=engine)

tabelas = inspect(engine).get_table_names()
print(f"Total de tabelas criadas: {len(tabelas)}")
for tabela in tabelas:
    print(f" - {tabela}")