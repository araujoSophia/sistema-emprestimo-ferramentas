import os

# Configurações globais do sistema Flask + SQLAlchemy


class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///emprestimos.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "chave-secreta-sistema-ferramentas"
