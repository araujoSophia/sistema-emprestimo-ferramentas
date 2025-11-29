from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMessageBox,
    QHBoxLayout,
    QGroupBox,
)
from PyQt5.QtCore import Qt
from utils.helpers import Helpers


class FuncionariosView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = None
        self.id_atual = None
        self.initUI()

    def set_controller(self, controller):
        self.controller = controller

    def initUI(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Título
        titulo = Helpers.criar_label_titulo("👥 Gerenciamento de Funcionários")
        layout.addWidget(titulo)

        # Grupo de cadastro/edição
        grupo_form = QGroupBox("Cadastrar/Editar Funcionário")
        grupo_form.setStyleSheet(
            """
            QGroupBox {
                font-weight: bold;
                border: 2px solid #A23B72;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #A23B72;
            }
        """
        )

        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setSpacing(10)

        # Campo ID oculto para edição
        # self.input_id = QLineEdit()
        # self.input_id.setVisible(False)

        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Digite o nome do funcionário...")

        self.input_matricula = QLineEdit()
        self.input_matricula.setPlaceholderText("Digite a matrícula...")

        self.input_departamento = QLineEdit()
        self.input_departamento.setPlaceholderText("Digite o departamento...")

        # form_layout.addRow("ID:", self.input_id)  # Oculto
        form_layout.addRow("Nome:", self.input_nome)
        form_layout.addRow("Matrícula:", self.input_matricula)
        form_layout.addRow("Departamento:", self.input_departamento)

        # Botões do formulário
        btn_layout_form = QHBoxLayout()
        self.btn_cadastrar = QPushButton("Cadastrar")
        self.btn_cadastrar.setProperty("class", "success")

        self.btn_editar = QPushButton("Editar")
        self.btn_editar.setProperty("class", "secondary")
        self.btn_editar.setVisible(False)

        self.btn_cancelar_edicao = QPushButton("Cancelar")
        self.btn_cancelar_edicao.setProperty("class", "danger")
        self.btn_cancelar_edicao.setVisible(False)

        self.btn_limpar = QPushButton("Limpar Campos")
        self.btn_limpar.setProperty("class", "secondary")

        btn_layout_form.addWidget(self.btn_cadastrar)
        btn_layout_form.addWidget(self.btn_editar)
        btn_layout_form.addWidget(self.btn_cancelar_edicao)
        btn_layout_form.addWidget(self.btn_limpar)
        btn_layout_form.addStretch()

        form_layout.addRow("", btn_layout_form)
        grupo_form.setLayout(form_layout)
        layout.addWidget(grupo_form)

        # Tabela de funcionários
        layout.addWidget(Helpers.criar_label_subtitulo("📊 Funcionários Cadastrados"))

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(5)
        self.tabela.setHorizontalHeaderLabels(
            ["ID", "Nome", "Matrícula", "Departamento", "Ações"]
        )
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(self.tabela)

        self.setLayout(layout)

    def get_id_atual(self):
        return self.id_atual

    def limpar_campos(self):
        self.id_atual = None
        self.input_nome.clear()
        self.input_matricula.clear()
        self.input_departamento.clear()
        self.modo_cadastro()
        self.input_nome.setFocus()

    def modo_cadastro(self):
        """Configura a interface para modo de cadastro"""
        self.btn_cadastrar.setVisible(True)
        self.btn_editar.setVisible(False)
        self.btn_cancelar_edicao.setVisible(False)
        # self.input_id.setVisible(False)

    def modo_edicao(self, funcionario):
        """Configura a interface para modo de edição"""
        self.id_atual = funcionario["id"]
        self.input_nome.setText(funcionario["nome"])
        self.input_matricula.setText(funcionario["matricula"])
        self.input_departamento.setText(funcionario["departamento"])

        self.btn_cadastrar.setVisible(False)
        self.btn_editar.setVisible(True)
        self.btn_cancelar_edicao.setVisible(True)
        # self.input_id.setVisible(True)

    def mostrar_erro(self, mensagem):
        QMessageBox.critical(self, "❌ Erro", mensagem)

    def mostrar_sucesso(self, mensagem):
        QMessageBox.information(self, "✅ Sucesso", mensagem)

    def preencher_tabela(self, funcionarios, on_editar_callback, on_excluir_callback):
        self.tabela.setRowCount(len(funcionarios))
        for row, funcionario in enumerate(funcionarios):
            self.tabela.setItem(row, 0, QTableWidgetItem(str(funcionario["id"])))
            self.tabela.setItem(row, 1, QTableWidgetItem(funcionario["nome"]))
            self.tabela.setItem(row, 2, QTableWidgetItem(funcionario["matricula"]))
            self.tabela.setItem(row, 3, QTableWidgetItem(funcionario["departamento"]))

            btn_layout = QHBoxLayout()
            btn_widget = QWidget()
            btn_layout.setContentsMargins(5, 5, 5, 5)
            btn_layout.setSpacing(10)
            btn_layout.addStretch()

            btn_editar = QPushButton("Editar")
            btn_editar.setProperty("class", "secondary")
            btn_editar.setFixedSize(70, 40)
            btn_editar.setStyleSheet("font-size: 9pt; padding: 2px;")
            btn_editar.clicked.connect(
                lambda checked, f=funcionario: on_editar_callback(f)
            )

            btn_excluir = QPushButton("Excluir")
            btn_excluir.setProperty("class", "danger")
            btn_excluir.setFixedSize(70, 40)
            btn_excluir.setStyleSheet("font-size: 9pt; padding: 2px;")
            btn_excluir.clicked.connect(
                lambda checked, f=funcionario: on_excluir_callback(f)
            )

            btn_layout.addWidget(btn_editar)
            btn_layout.addWidget(btn_excluir)
            btn_layout.addStretch()

            btn_widget.setLayout(btn_layout)
            self.tabela.setCellWidget(row, 4, btn_widget)

            self.tabela.setRowHeight(row, 55)
