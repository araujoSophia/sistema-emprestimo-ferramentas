from sqlalchemy.orm import sessionmaker, joinedload
from database import Database
from src.entities.emprestimo import Emprestimo
from datetime import datetime


class DevolucaoRepository:
    def __init__(self):
        self.db = Database()
        self.Session = sessionmaker(bind=self.db.engine)

    def registrar_devolucao(self, emprestimo_id):
        session = self.Session()
        try:
            emprestimo = (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .get(emprestimo_id)
            )

            if emprestimo:
                emprestimo.ativo = False
                emprestimo.data_devolucao_real = datetime.now()

                if emprestimo.ferramenta:
                    emprestimo.ferramenta.disponivel = True

                session.commit()
            return emprestimo
        except Exception as e:
            session.rollback()
            raise e
        finally:
            session.close()

    def listar_devolucoes(self):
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

    def buscar_devolucao_por_id(self, emprestimo_id):
        session = self.Session()
        try:
            return (
                session.query(Emprestimo)
                .options(
                    joinedload(Emprestimo.ferramenta),
                    joinedload(Emprestimo.funcionario),
                )
                .filter(Emprestimo.id == emprestimo_id, Emprestimo.ativo == False)
                .first()
            )
        finally:
            session.close()

    def calcular_estatisticas_atrasos(self):
        session = self.Session()
        try:
            devolucoes = (
                session.query(Emprestimo).filter(Emprestimo.ativo == False).all()
            )

            total = len(devolucoes)
            com_atraso = 0

            for devolucao in devolucoes:
                if (
                    devolucao.data_devolucao_real
                    and devolucao.data_devolucao_prevista
                    and devolucao.data_devolucao_real
                    > devolucao.data_devolucao_prevista
                ):
                    com_atraso += 1

            return {
                "total_devolucoes": total,
                "com_atraso": com_atraso,
                "no_prazo": total - com_atraso,
            }
        finally:
            session.close()
