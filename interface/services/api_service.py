import requests


class ApiService:
    def __init__(self, base_url="http://localhost:5000"):
        self.base_url = base_url

    def verificar_conexao(self):
        # Verifica se a API está respondendo
        try:
            response = requests.get(f"{self.base_url}/ferramentas", timeout=2)
            return response.status_code == 200
        except:
            return False

    # Ferramentas
    def listar_ferramentas(self):
        response = requests.get(f"{self.base_url}/ferramentas")
        return response.json() if response.status_code == 200 else []

    def cadastrar_ferramenta(self, nome, descricao, quantidade_total):
        response = requests.post(
            f"{self.base_url}/ferramentas",
            json={
                "nome": nome,
                "descricao": descricao,
                "quantidade_total": quantidade_total,
            },
        )
        return response

    def editar_ferramenta(self, id, nome, descricao, quantidade_total, disponivel=None):
        dados = {
            "nome": nome,
            "descricao": descricao,
            "quantidade_total": quantidade_total,
        }
        if disponivel is not None:
            dados["disponivel"] = disponivel

        response = requests.put(f"{self.base_url}/ferramentas/{id}", json=dados)
        return response

    def excluir_ferramenta(self, id):
        response = requests.delete(f"{self.base_url}/ferramentas/{id}")
        return response

    # Funcionários
    def listar_funcionarios(self):
        response = requests.get(f"{self.base_url}/funcionarios")
        return response.json() if response.status_code == 200 else []

    def cadastrar_funcionario(self, nome, matricula, departamento):
        response = requests.post(
            f"{self.base_url}/funcionarios",
            json={"nome": nome, "matricula": matricula, "departamento": departamento},
        )
        return response

    def editar_funcionario(self, id, nome, matricula, departamento):
        response = requests.put(
            f"{self.base_url}/funcionarios/{id}",
            json={"nome": nome, "matricula": matricula, "departamento": departamento},
        )
        return response

    def excluir_funcionario(self, id):
        response = requests.delete(f"{self.base_url}/funcionarios/{id}")
        return response

    # Empréstimos
    def listar_emprestimos(self):
        try:
            response = requests.get(f"{self.base_url}/emprestimos")
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Erro na API: {response.status_code}")
                return []
        except Exception as e:
            print(f"Erro ao listar empréstimos: {e}")
            return []

    def registrar_emprestimo(
        self, ferramenta_id, funcionario_id, data_devolucao_prevista_str
    ):
        response = requests.post(
            f"{self.base_url}/emprestimos",
            json={
                "ferramenta_id": ferramenta_id,
                "funcionario_id": funcionario_id,
                "data_devolucao_prevista": data_devolucao_prevista_str,  # Enviar data
            },
        )
        return response

    def editar_emprestimo(self, id, data_devolucao_prevista):
        response = requests.put(
            f"{self.base_url}/emprestimos/{id}",
            json={"data_devolucao_prevista": data_devolucao_prevista},
        )
        return response

    def excluir_emprestimo(self, id):
        response = requests.delete(f"{self.base_url}/emprestimos/{id}")
        return response

    # Devoluções
    def registrar_devolucao(self, emprestimo_id):
        try:
            response = requests.put(f"{self.base_url}/devolucoes/{emprestimo_id}")

            return response
        except Exception as e:
            return None
