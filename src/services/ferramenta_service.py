from src.repositories.ferramenta_repository import FerramentaRepository
from src.entities.ferramenta import Ferramenta


class FerramentaService:
    def __init__(self):
        self.repository = FerramentaRepository()

    def cadastrar(self, nome, descricao, quantidade_total):
        # REQUISITO 3: Não permite ferramentas sem nome ou quantidade negativa
        if not nome or quantidade_total < 0:
            return False, "Nome é obrigatório e quantidade não pode ser negativa"

        try:
            ferramenta = Ferramenta(nome, descricao, quantidade_total)
            self.repository.criar(ferramenta)
            return True, "Ferramenta cadastrada com sucesso"
        except Exception as e:
            return False, f"Erro ao cadastrar ferramenta: {str(e)}"

    def editar(self, id, dados):
        try:
            ferramenta = self.repository.buscar_por_id(id)
            if not ferramenta:
                return False, "Ferramenta não encontrada"

            # Atualiza apenas campos que foram fornecidos
            if "nome" in dados and dados["nome"] is not None:
                ferramenta.nome = dados["nome"]
            if "descricao" in dados and dados["descricao"] is not None:
                ferramenta.descricao = dados["descricao"]
            if "quantidade_total" in dados and dados["quantidade_total"] is not None:
                ferramenta.quantidade_total = dados["quantidade_total"]
            if "disponivel" in dados and dados["disponivel"] is not None:
                ferramenta.disponivel = dados["disponivel"]

            self.repository.atualizar(ferramenta)
            return True, "Ferramenta atualizada com sucesso"

        except Exception as e:
            return False, f"Erro ao editar ferramenta: {str(e)}"

    def excluir(self, id):
        try:
            if self.repository.verificar_emprestimos_ativos(id):
                return False, "Não é possível excluir ferramenta com empréstimos ativos"

            ferramenta = self.repository.excluir(id)
            if not ferramenta:
                return False, "Ferramenta não encontrada"

            return True, "Ferramenta excluída com sucesso"

        except Exception as e:
            return False, f"Erro ao excluir ferramenta: {str(e)}"

    def listar_todas(self):
        try:
            ferramentas = self.repository.listar_todos()
            return [ferramenta.to_dict() for ferramenta in ferramentas]
        except Exception as e:
            print(f"Erro ao listar ferramentas: {e}")
            return []

    def buscar_por_id(self, id):
        try:
            ferramenta = self.repository.buscar_por_id(id)
            return ferramenta.to_dict() if ferramenta else None
        except Exception as e:
            print(f"Erro ao buscar ferramenta: {e}")
            return None
