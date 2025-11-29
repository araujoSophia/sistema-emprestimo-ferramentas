from sqlalchemy.orm import sessionmaker, joinedload
from database import Database
from src.entities.emprestimo import Emprestimo


class EmprestimoRepository:
    def __init__(self):
        self.db = Database()
        self.Session = sessionmaker(bind=self.db.engine)

    def criar(self, emprestimo):
        session = self.Session()
        try:
            session.add(emprestimo)
            session.commit()
            return emprestimo
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_id(self, id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .get(id)
            )
        finally:
            session.close()

    def listar_todos(self):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .all()
            )
        finally:
            session.close()

    def listar_ativos(self):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .filter(Emprestimo.ativo == True)
                .all()
            )
        finally:
            session.close()

    def listar_finalizados(self):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .filter(Emprestimo.ativo == False)
                .all()
            )
        finally:
            session.close()

    def atualizar(self, emprestimo):
        session = self.Session()
        try:
            session.merge(emprestimo)
            session.commit()
            return emprestimo
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_ferramenta(self, ferramenta_id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .filter(Emprestimo.ferramenta_id == ferramenta_id)
                .all()
            )
        finally:
            session.close()

    def buscar_por_funcionario(self, funcionario_id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .filter(Emprestimo.funcionario_id == funcionario_id)
                .all()
            )
        finally:
            session.close()

    # REQUISITO 1: Não permite empréstimo de ferramenta não disponível
    def verificar_ferramenta_disponivel(self, ferramenta_id):
        session = self.Session()
        try:
            emprestimo_ativo = (
                session.query(Emprestimo)
                .filter(
                    Emprestimo.ferramenta_id == ferramenta_id, Emprestimo.ativo == True
                )
                .first()
            )
            return emprestimo_ativo is None
        finally:
            session.close()
