from sqlalchemy import Column, Integer, String, Boolean
from .base import Base


class Ferramenta(Base):
    __tablename__ = "ferramentas"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    descricao = Column(String(200))
    quantidade_total = Column(Integer, nullable=False)
    disponivel = Column(Boolean, default=True)

    def __init__(self, nome, descricao, quantidade_total):
        self.nome = nome
        self.descricao = descricao
        self.quantidade_total = quantidade_total
        self.disponivel = True

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "descricao": self.descricao,
            "quantidade_total": self.quantidade_total,
            "disponivel": self.disponivel,
        }
