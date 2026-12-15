from datetime import datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean,
    DateTime,
    ForeignKey,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.api.database import Base


class Perfil(Base):
    __tablename__ = "perfil"

    id_perfil: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(80), unique=True, nullable=False)
    descricao: Mapped[Optional[str]] = mapped_column(Text)

    usuarios: Mapped[List["Usuario"]] = relationship(back_populates="perfil")
    documentos: Mapped[List["Documento"]] = relationship(back_populates="perfil")


class Setor(Base):
    __tablename__ = "setor"

    id_setor: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    descricao: Mapped[Optional[str]] = mapped_column(Text)

    usuarios: Mapped[List["Usuario"]] = relationship(back_populates="setor")
    documentos: Mapped[List["Documento"]] = relationship(back_populates="setor")


class Usuario(Base):
    __tablename__ = "usuario"

    id_usuario: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(150), nullable=False)
    email: Mapped[str] = mapped_column(String(150), unique=True, nullable=False, index=True)
    senha_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    id_setor: Mapped[int] = mapped_column(ForeignKey("setor.id_setor"), nullable=False)
    id_perfil: Mapped[int] = mapped_column(ForeignKey("perfil.id_perfil"), nullable=False)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    setor: Mapped["Setor"] = relationship(back_populates="usuarios")
    perfil: Mapped["Perfil"] = relationship(back_populates="usuarios")
    documentos_cadastrados: Mapped[List["Documento"]] = relationship(
        back_populates="usuario_cadastro"
    )
    historico_acoes: Mapped[List["HistoricoAcao"]] = relationship(back_populates="usuario")
    permissoes: Mapped[List["PermissaoAcesso"]] = relationship(back_populates="usuario")
    solicitacoes: Mapped[List["SolicitacaoAcesso"]] = relationship(back_populates="usuario")


class Categoria(Base):
    __tablename__ = "categoria"

    id_categoria: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    descricao: Mapped[Optional[str]] = mapped_column(Text)

    documentos: Mapped[List["Documento"]] = relationship(back_populates="categoria")


class LocalFisico(Base):
    __tablename__ = "local_fisico"

    id_local: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    sala: Mapped[str] = mapped_column(String(60), nullable=False)
    estante: Mapped[Optional[str]] = mapped_column(String(60))
    caixa: Mapped[Optional[str]] = mapped_column(String(60))
    pasta: Mapped[Optional[str]] = mapped_column(String(60))

    documentos: Mapped[List["Documento"]] = relationship(back_populates="local_fisico")


class Documento(Base):
    __tablename__ = "documento"

    id_documento: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    codigo: Mapped[str] = mapped_column(String(60), unique=True, nullable=False, index=True)
    nome: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    assunto: Mapped[str] = mapped_column(String(255), nullable=False, index=True)
    descricao: Mapped[Optional[str]] = mapped_column(Text)
    tipo: Mapped[str] = mapped_column(String(40), nullable=False)
    ano: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    nivel_acesso: Mapped[str] = mapped_column(String(30), default="PUBLICO", nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="ATIVO", nullable=False)

    id_setor: Mapped[int] = mapped_column(ForeignKey("setor.id_setor"), nullable=False)
    id_perfil: Mapped[int] = mapped_column(ForeignKey("perfil.id_perfil"), nullable=False)
    id_local: Mapped[Optional[int]] = mapped_column(
        ForeignKey("local_fisico.id_local"), nullable=True
    )
    id_categoria: Mapped[int] = mapped_column(
        ForeignKey("categoria.id_categoria"), nullable=False
    )
    id_usuario_cadastrado: Mapped[int] = mapped_column(
        ForeignKey("usuario.id_usuario"), nullable=False
    )

    setor: Mapped["Setor"] = relationship(back_populates="documentos")
    perfil: Mapped["Perfil"] = relationship(back_populates="documentos")
    local_fisico: Mapped[Optional["LocalFisico"]] = relationship(back_populates="documentos")
    categoria: Mapped["Categoria"] = relationship(back_populates="documentos")
    usuario_cadastro: Mapped["Usuario"] = relationship(back_populates="documentos_cadastrados")

    arquivos_digitais: Mapped[List["ArquivoDigital"]] = relationship(
        back_populates="documento", cascade="all, delete-orphan"
    )
    historico_acoes: Mapped[List["HistoricoAcao"]] = relationship(
        back_populates="documento", cascade="all, delete-orphan"
    )
    permissoes: Mapped[List["PermissaoAcesso"]] = relationship(
        back_populates="documento", cascade="all, delete-orphan"
    )
    solicitacoes: Mapped[List["SolicitacaoAcesso"]] = relationship(
        back_populates="documento", cascade="all, delete-orphan"
    )

    relacoes_origem: Mapped[List["RelacaoDocumento"]] = relationship(
        foreign_keys="RelacaoDocumento.id_documento_origem",
        back_populates="documento_origem",
        cascade="all, delete-orphan",
    )
    relacoes_destino: Mapped[List["RelacaoDocumento"]] = relationship(
        foreign_keys="RelacaoDocumento.id_documento_destino",
        back_populates="documento_destino",
        cascade="all, delete-orphan",
    )


class RelacaoDocumento(Base):
    __tablename__ = "relacao_documento"
    __table_args__ = (
        UniqueConstraint(
            "id_documento_origem",
            "id_documento_destino",
            "tipo_relacao",
            name="uq_relacao_documentos",
        ),
    )

    id_relacao_documento: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True
    )
    id_documento_origem: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    id_documento_destino: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    tipo_relacao: Mapped[str] = mapped_column(String(50), nullable=False)

    documento_origem: Mapped["Documento"] = relationship(
        foreign_keys=[id_documento_origem], back_populates="relacoes_origem"
    )
    documento_destino: Mapped["Documento"] = relationship(
        foreign_keys=[id_documento_destino], back_populates="relacoes_destino"
    )


class ArquivoDigital(Base):
    __tablename__ = "arquivo_digital"

    id_arquivo: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_documento: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    nome_arquivo: Mapped[str] = mapped_column(String(255), nullable=False)
    caminho: Mapped[str] = mapped_column(String(500), nullable=False)
    formato: Mapped[str] = mapped_column(String(20), nullable=False)
    data_envio: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    documento: Mapped["Documento"] = relationship(back_populates="arquivos_digitais")


class HistoricoAcao(Base):
    __tablename__ = "historico_acao"

    id_historico: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario"), nullable=False)
    id_documento: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    tipo_acao: Mapped[str] = mapped_column(String(50), nullable=False)
    descricao: Mapped[Optional[str]] = mapped_column(Text)
    data_acao: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False, index=True
    )

    usuario: Mapped["Usuario"] = relationship(back_populates="historico_acoes")
    documento: Mapped["Documento"] = relationship(back_populates="historico_acoes")


class PermissaoAcesso(Base):
    __tablename__ = "permissao_acesso"
    __table_args__ = (
        UniqueConstraint("id_usuario", "id_documento", name="uq_permissao_usuario_documento"),
    )

    id_permissao: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario"), nullable=False)
    id_documento: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    visualizar: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)
    editar: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    excluir: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)

    usuario: Mapped["Usuario"] = relationship(back_populates="permissoes")
    documento: Mapped["Documento"] = relationship(back_populates="permissoes")


class SolicitacaoAcesso(Base):
    __tablename__ = "solicitacao_acesso"

    id_solicitacao: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    id_usuario: Mapped[int] = mapped_column(ForeignKey("usuario.id_usuario"), nullable=False)
    id_documento: Mapped[int] = mapped_column(
        ForeignKey("documento.id_documento", ondelete="CASCADE"), nullable=False
    )
    justificativa: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(String(30), default="PENDENTE", nullable=False)
    data_solicitacao: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )

    usuario: Mapped["Usuario"] = relationship(back_populates="solicitacoes")
    documento: Mapped["Documento"] = relationship(back_populates="solicitacoes")