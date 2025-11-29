from PyQt5.QtWidgets import QMessageBox
from interface.views.tela_principal import TelaPrincipalView
from interface.controllers.ferramentas_controller import FerramentasController
from interface.controllers.funcionarios_controller import FuncionariosController
from interface.controllers.emprestimos_controller import EmprestimosController
from interface.controllers.devolucoes_controller import DevolucoesController
from interface.services.api_service import ApiService


class TelaPrincipalController:
    def __init__(self):
        self.view = TelaPrincipalView()
        self.api_service = ApiService()
        self.setup_controllers()

    def setup_controllers(self):
        # Criar controladores para cada aba
        self.ferramentas_controller = FerramentasController(self.api_service)
        self.funcionarios_controller = FuncionariosController(self.api_service)
        self.emprestimos_controller = EmprestimosController(self.api_service)
        self.devolucoes_controller = DevolucoesController(self.api_service)

        # Conectar os callbacks
        self.ferramentas_controller.set_ferramentas_updated_callback(
            self.emprestimos_controller.on_ferramentas_updated
        )

        self.funcionarios_controller.set_funcionarios_updated_callback(
            self.emprestimos_controller.on_funcionarios_updated
        )

        # CORREÇÃO: Apenas UMA conexão para empréstimo registrado
        self.emprestimos_controller.set_emprestimo_registrado_callback(
            self.on_emprestimo_registrado_callback
        )

        # Conexões de devolução
        self.emprestimos_controller.set_devolucao_registrada_callback(
            self.on_devolucao_registrada
        )

        self.devolucoes_controller.set_devolucao_registrada_callback(
            self.on_devolucao_registrada
        )

        # Adicionar as abas à view principal
        self.view.tabs.addTab(self.ferramentas_controller.view, "🛠️ Ferramentas")
        self.view.tabs.addTab(self.funcionarios_controller.view, "👥 Funcionários")
        self.view.tabs.addTab(self.emprestimos_controller.view, "📋 Empréstimos")
        self.view.tabs.addTab(self.devolucoes_controller.view, "🔄 Devoluções")

        # Carregar dados iniciais
        self.carregar_dados_iniciais()

    def on_emprestimo_registrado_callback(self):
        """Atualiza ferramentas E devoluções quando um empréstimo é feito"""

        self.ferramentas_controller.carregar_dados()  # Atualiza disponibilidade
        self.devolucoes_controller.carregar_dados()  # Atualiza lista de empréstimos ativos

    def on_devolucao_registrada(self):
        """Atualiza TODOS os controllers quando uma devolução é feita"""
        self.ferramentas_controller.carregar_dados()  # Atualiza disponibilidade
        self.emprestimos_controller.carregar_dados()  # Atualiza lista de empréstimos
        self.devolucoes_controller.carregar_dados()  # Atualiza histórico

    def carregar_dados_iniciais(self):
        """Carrega dados iniciais em todos os controladores"""
        self.ferramentas_controller.carregar_dados()
        self.funcionarios_controller.carregar_dados()
        self.emprestimos_controller.carregar_dados()
        self.devolucoes_controller.carregar_dados()

    def show(self):
        self.view.show()
