from sqlalchemy.orm import sessionmaker
from database import Database
from src.entities.ferramenta import Ferramenta
from src.entities.emprestimo import Emprestimo


class FerramentaRepository:
    def __init__(self):
        self.db = Database()
        self.Session = sessionmaker(bind=self.db.engine)

    def criar(self, ferramenta):
        session = self.Session()
        try:
            session.add(ferramenta)
            session.commit()
            return ferramenta
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_id(self, id):
        session = self.Session()
        try:
            return session.query(Ferramenta).get(id)
        finally:
            session.close()

    def listar_todos(self):
        session = self.Session()
        try:
            return session.query(Ferramenta).all()
        finally:
            session.close()

    def atualizar(self, ferramenta):
        session = self.Session()
        try:
            session.merge(ferramenta)
            session.commit()
            return ferramenta
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def excluir(self, id):
        session = self.Session()
        try:
            ferramenta = session.query(Ferramenta).get(id)
            if ferramenta:
                session.delete(ferramenta)
                session.commit()
            return ferramenta
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def buscar_por_nome(self, nome):
        session = self.Session()
        try:
            return (
                session.query(Ferramenta)
                .filter(Ferramenta.nome.ilike(f"%{nome}%"))
                .all()
            )
        finally:
            session.close()

    def verificar_emprestimos_ativos(self, ferramenta_id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .filter(
                    Emprestimo.ferramenta_id == ferramenta_id, Emprestimo.ativo == True
                )
                .count()
                > 0
            )
        finally:
            session.close()
