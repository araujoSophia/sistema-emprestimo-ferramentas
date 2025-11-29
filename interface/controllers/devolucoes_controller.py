from interface.views.devolucoes_view import DevolucoesView


class DevolucoesController:
    def __init__(self, api_service):
        self.view = DevolucoesView()
        self.api_service = api_service
        self.emprestimos_ativos = []
        self.devolucoes = []
        self.setup_connections()

    def setup_connections(self):
        self.view.set_controller(self)
        self.view.btn_devolver.clicked.connect(self.registrar_devolucao)

    def carregar_dados(self):
        try:
            # Carregar todos os empréstimos
            todos_emprestimos = self.api_service.listar_emprestimos()

            # Separar ativos e devolvidos
            self.emprestimos_ativos = [e for e in todos_emprestimos if e["ativo"]]
            self.devolucoes = [e for e in todos_emprestimos if not e["ativo"]]

            # Atualizar interface
            self.view.atualizar_combo_emprestimos(self.emprestimos_ativos)
            self.view.preencher_tabela(self.devolucoes)

        except Exception as e:
            self.view.mostrar_erro(f"Erro ao carregar dados: {str(e)}")

    def on_ferramentas_updated(self, ferramentas):
        # Recarregar dados quando ferramentas mudam
        self.carregar_dados()

    def on_funcionarios_updated(self, funcionarios):
        # Recarregar dados quando funcionários mudam
        self.carregar_dados()

    # Callback para quando empréstimo é registrado
    def on_emprestimo_registrado(self):
        # Quando um empréstimo é registrado, recarregamos os dados
        self.carregar_dados()

    def set_devolucao_registrada_callback(self, callback):
        self.on_devolucao_registrada = callback

    def registrar_devolucao(self):
        emprestimo_index = self.view.combo_emprestimo.currentIndex()

        if emprestimo_index == -1:
            self.view.mostrar_erro("Selecione um empréstimo para devolver!")
            return

        emprestimo_id = self.view.combo_emprestimo.currentData()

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
