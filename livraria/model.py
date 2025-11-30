from datetime import datetime
from sqlalchemy.orm import Mapped, mapped_as_dataclass, registry, mapped_column
from sqlalchemy import func


table_registry = registry()

@mapped_as_dataclass(table_registry)
class Livro:
    __tablename__ = 'livros'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)
    nome: Mapped[str]
    genero: Mapped[str]


@mapped_as_dataclass(table_registry)
class User:
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(init=False, primary_key=True)


    username: Mapped[str] = mapped_column(unique=True)


    password: Mapped[str]
    email: Mapped[str] = mapped_column(unique=True)
    created_at: Mapped[datetime] = mapped_column(


        init=False, server_default=func.now()

    )




    
