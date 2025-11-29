from src.repositories.devolucao_repository import DevolucaoRepository
from src.repositories.ferramenta_repository import FerramentaRepository
from src.repositories.emprestimo_repository import EmprestimoRepository
from datetime import datetime


class DevolucaoService:
    def __init__(self):
        self.devolucao_repository = DevolucaoRepository()
        self.ferramenta_repository = FerramentaRepository()
        self.emprestimo_repository = EmprestimoRepository()

    def registrar_devolucao(self, emprestimo_id):
        try:
            # REQUISITO 2: Não permite devolução sem empréstimo ativo
            emprestimo = self.devolucao_repository.registrar_devolucao(emprestimo_id)

            if not emprestimo:
                return False, "Empréstimo não encontrado"

            return True, "Devolução registrada com sucesso"

        except Exception as e:
            return False, f"Erro ao registrar devolução: {str(e)}"

    def listar_devolucoes(self):
        try:
            devolucoes = self.devolucao_repository.listar_devolucoes()
            return [devolucao.to_dict() for devolucao in devolucoes]
        except Exception as e:
            print(f"Erro ao listar devoluções: {e}")
            return []

    def buscar_devolucao_por_id(self, emprestimo_id):
        try:
            devolucao = self.devolucao_repository.buscar_devolucao_por_id(emprestimo_id)
            return devolucao.to_dict() if devolucao else None
        except Exception as e:
            print(f"Erro ao buscar devolução: {e}")
            return None

    def calcular_estatisticas(self):
        try:
            return self.devolucao_repository.calcular_estatisticas_atrasos()
        except Exception as e:
            print(f"Erro ao calcular estatísticas: {e}")
            return {"total_devolucoes": 0, "com_atraso": 0, "no_prazo": 0}
