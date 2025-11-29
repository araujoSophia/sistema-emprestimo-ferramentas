from interface.views.funcionarios_view import FuncionariosView
from PyQt5.QtWidgets import QMessageBox


class FuncionariosController:
    def __init__(self, api_service):
        self.view = FuncionariosView()
        self.api_service = api_service
        self.funcionarios = []
        self.setup_connections()

    def setup_connections(self):
        self.view.set_controller(self)
        self.view.btn_cadastrar.clicked.connect(self.cadastrar_funcionario)
        self.view.btn_editar.clicked.connect(self.editar_funcionario)
        self.view.btn_cancelar_edicao.clicked.connect(self.view.modo_cadastro)
        self.view.btn_limpar.clicked.connect(self.view.limpar_campos)

    def carregar_dados(self):
        try:
            self.funcionarios = self.api_service.listar_funcionarios()
            self.view.preencher_tabela(
                self.funcionarios,
                self.editar_funcionario_click,
                self.excluir_funcionario_click,
            )

            if hasattr(self, "on_funcionarios_updated"):
                self.on_funcionarios_updated(self.funcionarios)

        except Exception as e:
            self.view.mostrar_erro(f"Erro ao carregar funcionários: {str(e)}")

    def cadastrar_funcionario(self):
        nome = self.view.input_nome.text().strip()
        matricula = self.view.input_matricula.text().strip()
        departamento = self.view.input_departamento.text().strip()

        if not nome or not matricula:
            self.view.mostrar_erro("Nome e matrícula são obrigatórios!")
            return

        try:
            response = self.api_service.cadastrar_funcionario(
                nome, matricula, departamento
            )

            if response.status_code == 201:
                self.view.mostrar_sucesso("Funcionário cadastrado com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()
            else:
                erro_msg = response.json().get("message", "Erro desconhecido")
                self.view.mostrar_erro(f"Erro ao cadastrar: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    # Método para editar funcionário (clicar no botão da tabela)
    def editar_funcionario_click(self, funcionario):
        self.view.modo_edicao(funcionario)

    def editar_funcionario(self):
        funcionario_id = self.view.get_id_atual()

        nome = self.view.input_nome.text().strip()
        matricula = self.view.input_matricula.text().strip()
        departamento = self.view.input_departamento.text().strip()

        if not funcionario_id or not nome or not matricula:
            self.view.mostrar_erro("Nome e matrícula são obrigatórios!")
            return

        try:
            response = self.api_service.editar_funcionario(
                funcionario_id, nome, matricula, departamento
            )

            if response.status_code == 200:
                self.view.mostrar_sucesso("Funcionário atualizado com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()
            else:
                erro_msg = response.json().get("message", "Erro ao editar funcionário")
                self.view.mostrar_erro(f"Erro ao editar: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def excluir_funcionario_click(self, funcionario):
        resposta = QMessageBox.question(
            self.view,
            "Confirmar Exclusão",
            f"Tem certeza que deseja excluir esse funcionário?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if resposta == QMessageBox.Yes:
            try:
                response = self.api_service.excluir_funcionario(funcionario["id"])

                if response.status_code == 200:
                    self.view.mostrar_sucesso("Funcionário excluído com sucesso!")
                    self.carregar_dados()
                else:
                    erro_msg = response.json().get(
                        "message", "Erro ao excluir funcionário"
                    )
                    self.view.mostrar_erro(f"Erro ao excluir: {erro_msg}")

            except Exception as e:
                self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def set_funcionarios_updated_callback(self, callback):
        self.on_funcionarios_updated = callback

    def get_funcionarios(self):
        return self.funcionarios
