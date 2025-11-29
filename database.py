from sqlalchemy import create_engine
from src.entities.base import Base
from src.entities.ferramenta import Ferramenta
from src.entities.funcionario import Funcionario
from src.entities.emprestimo import Emprestimo
from config import Config

# Configurações Banco de Dados


class Database:
    def __init__(self):
        self.engine = create_engine(Config.SQLALCHEMY_DATABASE_URI)
        self.create_tables()
        # self.populate_sample_data()

    def create_tables(self):
        Base.metadata.create_all(self.engine)
        print("Tabelas criadas com sucesso!")

    def populate_sample_data(self):
        from sqlalchemy.orm import sessionmaker

        Session = sessionmaker(bind=self.engine)
        session = Session()

        try:
            if session.query(Ferramenta).count() == 0:
                print("Adicionando dados de exemplo...")

                ferramentas = [
                    Ferramenta("Martelo", "Martelo de aço 500g", 5),
                    Ferramenta("Chave de Fenda", "Chave de fenda philips", 10),
                    Ferramenta("Alicate", "Alicate universal", 3),
                    Ferramenta("Serra", "Serra manual para madeira", 2),
                ]

                funcionarios = [
                    Funcionario("João Silva", "001", "Manutenção"),
                    Funcionario("Maria Santos", "002", "Produção"),
                    Funcionario("Pedro Oliveira", "003", "Qualidade"),
                ]

                for ferramenta in ferramentas:
                    session.add(ferramenta)
                for funcionario in funcionarios:
                    session.add(funcionario)

                session.commit()
                print("Dados de exemplo adicionados!")

        except Exception as e:
            print(f"Erro ao adicionar dados: {e}")
            session.rollback()
        finally:
            session.close()
