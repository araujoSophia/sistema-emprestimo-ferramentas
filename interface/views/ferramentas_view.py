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
    QTextEdit,
    QMessageBox,
    QHBoxLayout,
    QGroupBox,
)
from PyQt5.QtCore import Qt
from utils.helpers import Helpers


class FerramentasView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = None
        self.id_atual = None  # Armazena ID internamente
        self.initUI()

    def set_controller(self, controller):
        self.controller = controller

    def initUI(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Título
        titulo = Helpers.criar_label_titulo("🛠️ Gerenciamento de Ferramentas")
        layout.addWidget(titulo)

        # Grupo de cadastro/edição
        grupo_form = QGroupBox("Cadastrar/Editar Ferramenta")
        grupo_form.setStyleSheet(
            """
            QGroupBox {
                font-weight: bold;
                border: 2px solid #2E86AB;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #2E86AB;
            }
        """
        )

        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setSpacing(10)

        self.input_nome = QLineEdit()
        self.input_nome.setPlaceholderText("Digite o nome da ferramenta...")

        self.input_descricao = QTextEdit()
        self.input_descricao.setPlaceholderText("Digite a descrição da ferramenta...")
        self.input_descricao.setMaximumHeight(80)

        self.input_quantidade = QLineEdit()
        self.input_quantidade.setPlaceholderText("Quantidade disponível")

        # Campo ID oculto para edição
        # self.input_id = QLineEdit()
        # self.input_id.setVisible(False)  # Oculto - usado apenas para edição

        # form_layout.addRow("ID:", self.input_id)  # Oculto
        form_layout.addRow("Nome:", self.input_nome)
        form_layout.addRow("Descrição:", self.input_descricao)
        form_layout.addRow("Quantidade:", self.input_quantidade)

        # Botões do formulário
        btn_layout_form = QHBoxLayout()
        self.btn_cadastrar = QPushButton("Cadastrar")
        self.btn_cadastrar.setProperty("class", "success")

        self.btn_editar = QPushButton("Editar")
        self.btn_editar.setProperty("class", "secondary")
        self.btn_editar.setVisible(False)  # Inicialmente oculto

        self.btn_cancelar_edicao = QPushButton("Cancelar")
        self.btn_cancelar_edicao.setProperty("class", "danger")
        self.btn_cancelar_edicao.setVisible(False)  # Inicialmente oculto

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

        # Tabela de ferramentas
        layout.addWidget(Helpers.criar_label_subtitulo("📋 Ferramentas Cadastradas"))

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(6)
        self.tabela.setHorizontalHeaderLabels(
            ["ID", "Nome", "Descrição", "Quantidade", "Disponível", "Ações"]
        )
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(self.tabela)

        self.setLayout(layout)

    def get_id_atual(self):
        return self.id_atual

    def limpar_campos(self):
        self.id_atual = None  # LIMPA o ID interno
        self.input_nome.clear()
        self.input_descricao.clear()
        self.input_quantidade.clear()
        self.modo_cadastro()  # Volta para modo cadastro
        self.input_nome.setFocus()

    def modo_cadastro(self):
        """Configura a interface para modo de cadastro"""
        self.btn_cadastrar.setVisible(True)
        self.btn_editar.setVisible(False)
        self.btn_cancelar_edicao.setVisible(False)
        # self.input_id.setVisible(False)

    def modo_edicao(self, ferramenta):
        """Configura a interface para modo de edição"""
        self.id_atual = ferramenta["id"]  # ARMAZENA o ID internamente
        self.input_nome.setText(ferramenta["nome"])
        self.input_descricao.setText(ferramenta["descricao"])
        self.input_quantidade.setText(str(ferramenta["quantidade_total"]))

        self.btn_cadastrar.setVisible(False)
        self.btn_editar.setVisible(True)
        self.btn_cancelar_edicao.setVisible(True)

    def mostrar_erro(self, mensagem):
        QMessageBox.critical(self, "❌ Erro", mensagem)

    def mostrar_sucesso(self, mensagem):
        QMessageBox.information(self, "✅ Sucesso", mensagem)

    def preencher_tabela(self, ferramentas, on_editar_callback, on_excluir_callback):
        self.tabela.setRowCount(len(ferramentas))
        for row, ferramenta in enumerate(ferramentas):
            self.tabela.setItem(row, 0, QTableWidgetItem(str(ferramenta["id"])))
            self.tabela.setItem(row, 1, QTableWidgetItem(ferramenta["nome"]))
            self.tabela.setItem(row, 2, QTableWidgetItem(ferramenta["descricao"]))
            self.tabela.setItem(
                row, 3, QTableWidgetItem(str(ferramenta["quantidade_total"]))
            )

            disponivel_item = QTableWidgetItem(
                "✅ Sim" if ferramenta["disponivel"] else "❌ Não"
            )
            if not ferramenta["disponivel"]:
                disponivel_item.setForeground(Qt.red)
            self.tabela.setItem(row, 4, disponivel_item)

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
                lambda checked, f=ferramenta: on_editar_callback(f)
            )

            btn_excluir = QPushButton("Excluir")
            btn_excluir.setProperty("class", "danger")
            btn_excluir.setFixedSize(70, 40)
            btn_excluir.setStyleSheet("font-size: 9pt; padding: 2px;")
            btn_excluir.clicked.connect(
                lambda checked, f=ferramenta: on_excluir_callback(f)
            )

            btn_layout.addWidget(btn_editar)
            btn_layout.addWidget(btn_excluir)
            btn_layout.addStretch()

            btn_widget.setLayout(btn_layout)
            self.tabela.setCellWidget(row, 5, btn_widget)

            self.tabela.setRowHeight(row, 55)
