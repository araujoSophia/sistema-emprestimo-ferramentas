from sqlalchemy.orm import sessionmaker
from database import Database
from src.entities.funcionario import Funcionario
from src.entities.emprestimo import Emprestimo


class FuncionarioRepository:
    def __init__(self):
        self.db = Database()
        self.Session = sessionmaker(bind=self.db.engine)

    def criar(self, funcionario):
        session = self.Session()
        try:
            session.add(funcionario)
            session.commit()
            return funcionario
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_id(self, id):
        session = self.Session()
        try:
            return session.query(Funcionario).get(id)
        finally:
            session.close()

    def listar_todos(self):
        session = self.Session()
        try:
            return session.query(Funcionario).all()
        finally:
            session.close()

    def atualizar(self, funcionario):
        session = self.Session()
        try:
            session.merge(funcionario)
            session.commit()
            return funcionario
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def excluir(self, id):
        session = self.Session()
        try:
            funcionario = session.query(Funcionario).get(id)
            if funcionario:
                session.delete(funcionario)
                session.commit()
            return funcionario
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_matricula(self, matricula):
        session = self.Session()
        try:
            return (
                session.query(Funcionario)
                .filter(Funcionario.matricula == matricula)
                .first()
            )
        finally:
            session.close()

    def verificar_emprestimos_ativos(self, funcionario_id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .filter(
                    Emprestimo.funcionario_id == funcionario_id,
                    Emprestimo.ativo == True,
                )
                .count()
                > 0
            )
        finally:
            session.close()
