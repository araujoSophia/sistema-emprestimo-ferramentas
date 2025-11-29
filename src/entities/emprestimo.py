from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from datetime import datetime
from .base import Base


class Emprestimo(Base):
    __tablename__ = "emprestimos"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ferramenta_id = Column(Integer, ForeignKey("ferramentas.id"), nullable=False)
    funcionario_id = Column(Integer, ForeignKey("funcionarios.id"), nullable=False)
    data_emprestimo = Column(DateTime, default=datetime.now)
    data_devolucao_prevista = Column(DateTime, nullable=False)
    data_devolucao_real = Column(DateTime)
    ativo = Column(Boolean, default=True)

    # Relacionamentos
    ferramenta = relationship("Ferramenta")
    funcionario = relationship("Funcionario")

    def __init__(self, ferramenta_id, funcionario_id, data_devolucao_prevista):
        self.ferramenta_id = ferramenta_id
        self.funcionario_id = funcionario_id
        self.data_devolucao_prevista = data_devolucao_prevista
        self.ativo = True

    def to_dict(self):
        # Tentar acessar os relacionamentos de forma segura
        ferramenta_nome = None
        funcionario_nome = None

        try:
            if self.ferramenta:
                ferramenta_nome = self.ferramenta.nome
        except:
            ferramenta_nome = "N/A"

        try:
            if self.funcionario:
                funcionario_nome = self.funcionario.nome
        except:
            funcionario_nome = "N/A"

        return {
            "id": self.id,
            "ferramenta_id": self.ferramenta_id,
            "funcionario_id": self.funcionario_id,
            "data_emprestimo": (
                self.data_emprestimo.isoformat() if self.data_emprestimo else None
            ),
            "data_devolucao_prevista": (
                self.data_devolucao_prevista.isoformat()
                if self.data_devolucao_prevista
                else None
            ),
            "data_devolucao_real": (
                self.data_devolucao_real.isoformat()
                if self.data_devolucao_real
                else None
            ),
            "ativo": self.ativo,
            "ferramenta_nome": ferramenta_nome,
            "funcionario_nome": funcionario_nome,
        }
