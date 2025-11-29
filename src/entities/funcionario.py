from sqlalchemy import Column, Integer, String
from .base import Base


class Funcionario(Base):
    __tablename__ = "funcionarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String(100), nullable=False)
    matricula = Column(String(20), unique=True, nullable=False)
    departamento = Column(String(50))

    def __init__(self, nome, matricula, departamento):
        self.nome = nome
        self.matricula = matricula
        self.departamento = departamento

    def to_dict(self):
        return {
            "id": self.id,
            "nome": self.nome,
            "matricula": self.matricula,
            "departamento": self.departamento,
        }
