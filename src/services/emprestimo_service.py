from src.repositories.emprestimo_repository import EmprestimoRepository
from src.repositories.ferramenta_repository import FerramentaRepository
from src.repositories.funcionario_repository import FuncionarioRepository
from src.entities.emprestimo import Emprestimo
from datetime import datetime, timedelta


class EmprestimoService:
    def __init__(self):
        self.emprestimo_repository = EmprestimoRepository()
        self.ferramenta_repository = FerramentaRepository()
        self.funcionario_repository = FuncionarioRepository()

    def registrar(self, ferramenta_id, funcionario_id, data_devolucao_prevista):
        try:
            ferramenta = self.ferramenta_repository.buscar_por_id(ferramenta_id)
            if not ferramenta:
                return False, "Ferramenta não encontrada"

            funcionario = self.funcionario_repository.buscar_por_id(funcionario_id)
            if not funcionario:
                return False, "Funcionário não encontrado"

            # REQUISITO 1: Não permite empréstimo de ferramenta não disponível
            if not self.emprestimo_repository.verificar_ferramenta_disponivel(
                ferramenta_id
            ):
                return False, "Ferramenta não está disponível para empréstimo"

            # Converte string para datetime
            try:
                # Formato esperado: "2025-11-30"
                data_devolucao = datetime.strptime(data_devolucao_prevista, "%Y-%m-%d")

                # Valida se a data é futura
                if data_devolucao.date() <= datetime.now().date():
                    return False, "Data de devolução deve ser futura"

            except ValueError:
                return False, "Formato de data inválido. Use YYYY-MM-DD"

            # Cria empréstimo com a data diretamente
            emprestimo = Emprestimo(ferramenta_id, funcionario_id, data_devolucao)
            self.emprestimo_repository.criar(emprestimo)

            # Atualiza status da ferramenta
            ferramenta.disponivel = False
            self.ferramenta_repository.atualizar(ferramenta)

            return True, "Empréstimo registrado com sucesso"

        except Exception as e:
            return False, f"Erro ao registrar empréstimo: {str(e)}"

    def editar(self, id, dados):
        # EDIÇÃO de empréstimo
        try:
            emprestimo = self.emprestimo_repository.buscar_por_id(id)
            if not emprestimo:
                return False, "Empréstimo não encontrado"

            if "data_devolucao_prevista" in dados and dados["data_devolucao_prevista"]:
                try:
                    nova_data = datetime.fromisoformat(
                        dados["data_devolucao_prevista"].replace("Z", "+00:00")
                    )
                    emprestimo.data_devolucao_prevista = nova_data
                    self.emprestimo_repository.atualizar(emprestimo)
                except ValueError:
                    return False, "Formato de data inválido"

            return True, "Empréstimo atualizado com sucesso"

        except Exception as e:
            return False, f"Erro ao editar empréstimo: {str(e)}"

    def excluir(self, id):
        # EXCLUSÃO de empréstimo
        try:
            emprestimo = self.emprestimo_repository.buscar_por_id(id)
            if not emprestimo:
                return False, "Empréstimo não encontrado"

            # Não permite excluir empréstimos ativos
            if emprestimo.ativo:
                return (
                    False,
                    "Não é possível excluir empréstimos ativos. Registre a devolução primeiro.",
                )

            self.emprestimo_repository.excluir(id)
            return True, "Empréstimo excluído com sucesso"

        except Exception as e:
            return False, f"Erro ao excluir empréstimo: {str(e)}"

    def listar_todos(self, apenas_ativos=False):
        try:
            if apenas_ativos:
                emprestimos = self.emprestimo_repository.listar_ativos()
            else:
                emprestimos = self.emprestimo_repository.listar_todos()

            return [emprestimo.to_dict() for emprestimo in emprestimos]
        except Exception as e:
            print(f"Erro ao listar empréstimos: {e}")
            return []

    def buscar_por_id(self, id):
        try:
            emprestimo = self.emprestimo_repository.buscar_por_id(id)
            return emprestimo.to_dict() if emprestimo else None
        except Exception as e:
            print(f"Erro ao buscar empréstimo: {e}")
            return None

    def listar_por_ferramenta(self, ferramenta_id):
        try:
            emprestimos = self.emprestimo_repository.buscar_por_ferramenta(
                ferramenta_id
            )
            return [emprestimo.to_dict() for emprestimo in emprestimos]
        except Exception as e:
            print(f"Erro ao listar empréstimos por ferramenta: {e}")
            return []

    def listar_por_funcionario(self, funcionario_id):
        try:
            emprestimos = self.emprestimo_repository.buscar_por_funcionario(
                funcionario_id
            )
            return [emprestimo.to_dict() for emprestimo in emprestimos]
        except Exception as e:
            print(f"Erro ao listar empréstimos por funcionário: {e}")
            return []
