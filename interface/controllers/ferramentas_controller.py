from PyQt5.QtWidgets import QMessageBox
from interface.views.ferramentas_view import FerramentasView


class FerramentasController:
    def __init__(self, api_service):
        self.view = FerramentasView()
        self.api_service = api_service
        self.ferramentas = []
        self.setup_connections()

    def setup_connections(self):
        self.view.set_controller(self)
        self.view.btn_cadastrar.clicked.connect(self.cadastrar_ferramenta)
        self.view.btn_editar.clicked.connect(self.editar_ferramenta)
        self.view.btn_cancelar_edicao.clicked.connect(self.view.modo_cadastro)
        self.view.btn_limpar.clicked.connect(self.view.limpar_campos)

    def carregar_dados(self):
        try:
            self.ferramentas = self.api_service.listar_ferramentas()

            for f in self.ferramentas:
                status = "✅ Disponível" if f["disponivel"] else "❌ Emprestada"
                print(f"   {f['nome']} - {status}")

            self.view.preencher_tabela(
                self.ferramentas,
                self.editar_ferramenta_click,
                self.excluir_ferramenta_click,
            )

            if hasattr(self, "on_ferramentas_updated"):
                self.on_ferramentas_updated(self.ferramentas)

        except Exception as e:
            self.view.mostrar_erro(f"Erro ao carregar ferramentas: {str(e)}")

    def cadastrar_ferramenta(self):
        nome = self.view.input_nome.text().strip()
        descricao = self.view.input_descricao.toPlainText().strip()
        quantidade_text = self.view.input_quantidade.text().strip()

        if not nome or not quantidade_text:
            self.view.mostrar_erro("Nome e quantidade são obrigatórios!")
            return

        try:
            quantidade = int(quantidade_text)
            if quantidade < 0:
                self.view.mostrar_erro("Quantidade não pode ser negativa!")
                return
        except ValueError:
            self.view.mostrar_erro("Quantidade deve ser um número válido!")
            return

        try:
            response = self.api_service.cadastrar_ferramenta(
                nome, descricao, quantidade
            )

            if response.status_code == 201:
                self.view.mostrar_sucesso("Ferramenta cadastrada com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()
            else:
                erro_msg = response.json().get("message", "Erro desconhecido")
                self.view.mostrar_erro(f"Erro ao cadastrar: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def editar_ferramenta_click(self, ferramenta):
        self.view.modo_edicao(ferramenta)

    def editar_ferramenta(self):
        # MUDANÇA: Pegar ID do view em vez do input
        ferramenta_id = self.view.get_id_atual()

        nome = self.view.input_nome.text().strip()
        descricao = self.view.input_descricao.toPlainText().strip()
        quantidade_text = self.view.input_quantidade.text().strip()

        if not ferramenta_id or not nome or not quantidade_text:
            self.view.mostrar_erro("Todos os campos são obrigatórios!")
            return

        try:
            quantidade = int(quantidade_text)
            if quantidade < 0:
                self.view.mostrar_erro("Quantidade não pode ser negativa!")
                return
        except ValueError:
            self.view.mostrar_erro("Quantidade deve ser um número válido!")
            return

        try:
            response = self.api_service.editar_ferramenta(
                ferramenta_id, nome, descricao, quantidade
            )

            if response.status_code == 200:
                self.view.mostrar_sucesso("Ferramenta atualizada com sucesso!")
                self.view.limpar_campos()
                self.carregar_dados()
            else:
                erro_msg = response.json().get("message", "Erro ao editar ferramenta")
                self.view.mostrar_erro(f"Erro ao editar: {erro_msg}")

        except Exception as e:
            self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def excluir_ferramenta_click(self, ferramenta):
        resposta = QMessageBox.question(
            self.view,
            "Confirmar Exclusão",
            f"Tem certeza que deseja excluir essa ferramenta?",
            QMessageBox.Yes | QMessageBox.No,
        )

        if resposta == QMessageBox.Yes:
            try:
                response = self.api_service.excluir_ferramenta(ferramenta["id"])

                if response.status_code == 200:
                    self.view.mostrar_sucesso("Ferramenta excluída com sucesso!")
                    self.carregar_dados()
                else:
                    erro_msg = response.json().get(
                        "message", "Erro ao excluir ferramenta"
                    )
                    self.view.mostrar_erro(f"Erro ao excluir: {erro_msg}")

            except Exception as e:
                self.view.mostrar_erro(f"Não foi possível conectar à API: {str(e)}")

    def set_ferramentas_updated_callback(self, callback):
        self.on_ferramentas_updated = callback
