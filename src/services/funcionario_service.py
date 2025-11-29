from src.repositories.funcionario_repository import FuncionarioRepository
from src.entities.funcionario import Funcionario


class FuncionarioService:
    def __init__(self):
        self.repository = FuncionarioRepository()

    def cadastrar(self, nome, matricula, departamento):
        if not nome or not matricula:
            return False, "Nome e matrícula são obrigatórios"

        try:
            # Verifica se matrícula já existe
            funcionario_existente = self.repository.buscar_por_matricula(matricula)
            if funcionario_existente:
                return False, "Matrícula já cadastrada"

            funcionario = Funcionario(nome, matricula, departamento)
            self.repository.criar(funcionario)
            return True, "Funcionário cadastrado com sucesso"
        except Exception as e:
            return False, f"Erro ao cadastrar funcionário: {str(e)}"

    def editar(self, id, dados):
        try:
            funcionario = self.repository.buscar_por_id(id)
            if not funcionario:
                return False, "Funcionário não encontrado"

            campos_permitidos = {"nome", "matricula", "departamento"}
            for campo, valor in dados.items():
                if campo in campos_permitidos and valor is not None:
                    setattr(funcionario, campo, valor)

            self.repository.atualizar(funcionario)
            return True, "Funcionário atualizado com sucesso"

        except Exception as e:
            return False, f"Erro ao editar funcionário: {str(e)}"

    def excluir(self, id):
        try:
            if self.repository.verificar_emprestimos_ativos(id):
                return (
                    False,
                    "Não é possível excluir funcionário com empréstimos ativos",
                )

            funcionario = self.repository.excluir(id)
            if not funcionario:
                return False, "Funcionário não encontrado"

            return True, "Funcionário excluído com sucesso"

        except Exception as e:
            return False, f"Erro ao excluir funcionário: {str(e)}"

    def listar_todos(self):
        try:
            funcionarios = self.repository.listar_todos()
            return [funcionario.to_dict() for funcionario in funcionarios]
        except Exception as e:
            print(f"Erro ao listar funcionários: {e}")
            return []

    def buscar_por_id(self, id):
        try:
            funcionario = self.repository.buscar_por_id(id)
            return funcionario.to_dict() if funcionario else None
        except Exception as e:
            print(f"Erro ao buscar funcionário: {e}")
            return None

    def buscar_por_matricula(self, matricula):
        try:
            funcionario = self.repository.buscar_por_matricula(matricula)
            return funcionario.to_dict() if funcionario else None
        except Exception as e:
            print(f"Erro ao buscar funcionário por matrícula: {e}")
            return None
