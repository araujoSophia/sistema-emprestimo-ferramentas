from interface.views.emprestimos_view import EmprestimosView
from PyQt5.QtCore import QDate


class EmprestimosController:
    def __init__(self, api_service):
        self.view = EmprestimosView()
        self.api_service = api_service
        self.ferramentas_disponiveis = []
        self.funcionarios = []
        self.emprestimos_ativos = []
        self.setup_connections()

    def setup_connections(self):
        self.view.set_controller(self)
        self.view.btn_emprestar.clicked.connect(self.registrar_emprestimo)
        self.view.btn_editar.clicked.connect(self.editar_emprestimo)
        self.view.btn_cancelar_edicao.clicked.connect(self.view.modo_cadastro)
        self.view.btn_limpar.clicked.connect(self.view.limpar_campos)

    def carregar_dados(self):
        try:
            # Carrega ferramentas disponíveis
            todas_ferramentas = self.api_service.listar_ferramentas()
            self.ferramentas_disponiveis = [
                f for f in todas_ferramentas if f["disponivel"]
            ]

            # Carrega funcionários
            self.funcionarios = self.api_service.listar_funcionarios()

            # Carrega empréstimos ativos
            todos_emprestimos = self.api_service.listar_emprestimos()
            self.emprestimos_ativos = [e for e in todos_emprestimos if e["ativo"]]

            # Atualizar interface
            self.atualizar_combos()
            self.view.preencher_tabela(
                self.emprestimos_ativos,
                self.editar_emprestimo_click,
                self.devolver_emprestimo,
            )

        except Exception as e:
            self.view.mostrar_erro(f"Erro ao carregar dados: {str(e)}")

    def atualizar_combos(self):
        self.view.atualizar_combos(self.ferramentas_disponiveis, self.funcionarios)

    def on_ferramentas_updated(self, ferramentas):
        self.ferramentas_disponiveis = [f for f in ferramentas if f["disponivel"]]
        self.atualizar_combos()

    def on_funcionarios_updated(self, funcionarios):
        self.funcionarios = funcionarios
        self.atualizar_combos()

    def registrar_emprestimo(self):
        ferramenta_index = self.view.combo_ferramenta.currentIndex()
        funcionario_index = self.view.combo_funcionario.currentIndex()

        if ferramenta_index == -1 or funcionario_index == -1:
            self.view.mostrar_erro("Selecione uma ferramenta e um funcionário!")
            return

        # Pega a data diretamente do date picker
        data_devolucao_prevista = self.view.date_devolucao_prevista.date()
        data_hoje = QDate.currentDate()

        if data_devolucao_prevista <= data_hoje:
            self.view.mostrar_erro("A data de devolução deve ser futura!")
            return

        # Converte QDate para string no formato YYYY-MM-DD
        data_devolucao_prevista_str = data_devolucao_prevista.toString("yyyy-MM-dd")

        ferramenta_id = self.view.combo_ferramenta.currentData()
        funcionario_id = self.view.combo_funcionario.currentData()

        try:
            response = self.api_service.registrar_emprestimo(
                ferramenta_id,
                funcionario_id,
                data_devolucao_prevista_str,
            )

            if response.status_code == 201:
                self.view.mostrar_sucesso("Empréstimo registrado com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()

                if hasattr(self, "on_emprestimo_registrado"):
                    self.on_emprestimo_registrado()

            else:
                erro_msg = response.json().get("message", "Erro desconhecido")
                self.view.mostrar_erro(f"Erro ao registrar empréstimo: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def editar_emprestimo_click(self, emprestimo):
        try:

            todas_ferramentas = self.api_service.listar_ferramentas()

            self.view.modo_edicao(emprestimo, todas_ferramentas)

        except Exception as e:
            self.view.mostrar_erro(f"Erro ao preparar edição: {str(e)}")

    def editar_emprestimo(self):
        emprestimo_id = self.view.get_id_atual()
        data_prevista = self.view.date_devolucao_prevista.date()

        if not emprestimo_id:
            self.view.mostrar_erro("ID do empréstimo é obrigatório!")
            return

        try:
            emprestimo_id = int(emprestimo_id)
            data_prevista_str = data_prevista.toString("yyyy-MM-dd")

            response = self.api_service.editar_emprestimo(
                emprestimo_id, data_prevista_str
            )

            if response.status_code == 200:
                self.view.mostrar_sucesso("Empréstimo atualizado com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()
            else:
                erro_msg = response.json().get("message", "Erro ao editar empréstimo")
                self.view.mostrar_erro(f"Erro ao editar: {erro_msg}")

        except ValueError:
            self.view.mostrar_erro("ID deve ser um número válido!")
            return
        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def set_devolucao_registrada_callback(self, callback):
        self.on_devolucao_registrada = callback

    def devolver_emprestimo(self, emprestimo_id):
        try:
            response = self.api_service.registrar_devolucao(emprestimo_id)

            if response.status_code == 200:
                self.view.mostrar_sucesso("Devolução registrada com sucesso!")
                self.carregar_dados()

                if hasattr(self, "on_devolucao_registrada"):
                    self.on_devolucao_registrada()

            else:
                erro_msg = response.json().get("message", "Erro desconhecido")
                self.view.mostrar_erro(f"Erro ao registrar devolução: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def set_emprestimo_registrado_callback(self, callback):
        self.on_emprestimo_registrado = callback
