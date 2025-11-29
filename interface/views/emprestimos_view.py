from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QFormLayout,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView,
    QLabel,
    QComboBox,
    QLineEdit,
    QMessageBox,
    QHBoxLayout,
    QGroupBox,
    QDateEdit,
)
from PyQt5.QtCore import Qt, QDate
from datetime import datetime, timedelta
from utils.helpers import Helpers


class EmprestimosView(QWidget):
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
        titulo = Helpers.criar_label_titulo("📋 Gerenciamento de Empréstimos")
        layout.addWidget(titulo)

        # Grupo de empréstimo/edição
        grupo_emprestimo = QGroupBox("Registrar/Editar Empréstimo")
        grupo_emprestimo.setStyleSheet(
            """
            QGroupBox {
                font-weight: bold;
                border: 2px solid #F39C12;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #F39C12;
            }
        """
        )

        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setSpacing(10)

        # Campo ID oculto para edição
        # self.input_id = QLineEdit()
        # self.input_id.setVisible(False)

        self.combo_ferramenta = QComboBox()
        self.combo_ferramenta.setPlaceholderText(
            "Selecione uma ferramenta disponível..."
        )

        self.combo_funcionario = QComboBox()
        self.combo_funcionario.setPlaceholderText("Selecione um funcionário...")

        # Data de devolução prevista
        self.date_devolucao_prevista = QDateEdit()
        self.date_devolucao_prevista.setCalendarPopup(True)
        self.date_devolucao_prevista.setDate(QDate.currentDate().addDays(7))
        self.date_devolucao_prevista.setMinimumDate(QDate.currentDate().addDays(1))

        # form_layout.addRow("ID:", self.input_id)  # Oculto
        form_layout.addRow("Ferramenta:", self.combo_ferramenta)
        form_layout.addRow("Funcionário:", self.combo_funcionario)
        form_layout.addRow("Devolução Prevista:", self.date_devolucao_prevista)

        # Botões do formulário
        btn_layout_form = QHBoxLayout()
        self.btn_emprestar = QPushButton("Registrar Empréstimo")
        self.btn_emprestar.setProperty("class", "success")

        self.btn_editar = QPushButton("Editar Empréstimo")
        self.btn_editar.setProperty("class", "secondary")
        self.btn_editar.setVisible(False)

        self.btn_cancelar_edicao = QPushButton("Cancelar")
        self.btn_cancelar_edicao.setProperty("class", "danger")
        self.btn_cancelar_edicao.setVisible(False)

        self.btn_limpar = QPushButton("Limpar Campos")
        self.btn_limpar.setProperty("class", "secondary")

        btn_layout_form.addWidget(self.btn_emprestar)
        btn_layout_form.addWidget(self.btn_editar)
        btn_layout_form.addWidget(self.btn_cancelar_edicao)
        btn_layout_form.addWidget(self.btn_limpar)
        btn_layout_form.addStretch()

        form_layout.addRow("", btn_layout_form)
        grupo_emprestimo.setLayout(form_layout)
        layout.addWidget(grupo_emprestimo)

        # Tabela de empréstimos ativos
        layout.addWidget(Helpers.criar_label_subtitulo("📈 Empréstimos Ativos"))

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(7)
        self.tabela.setHorizontalHeaderLabels(
            [
                "ID",
                "Ferramenta",
                "Funcionário",
                "Data Empréstimo",
                "Devolução Prevista",
                "Status",
                "Ações",
            ]
        )

        header = self.tabela.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.Stretch)
        header.setSectionResizeMode(6, QHeaderView.ResizeToContents)

        layout.addWidget(self.tabela)

        self.setLayout(layout)

    def get_id_atual(self):
        return self.id_atual

    def limpar_campos(self):
        self.id_atual = None
        self.date_devolucao_prevista.setDate(QDate.currentDate().addDays(7))
        self.combo_ferramenta.setCurrentIndex(-1)
        self.combo_funcionario.setCurrentIndex(-1)

        # Garantir que campos estejam habilitados ao limpar
        self.combo_ferramenta.setEnabled(True)
        self.combo_funcionario.setEnabled(True)
        self.date_devolucao_prevista.setEnabled(True)

        self.modo_cadastro()

    def modo_cadastro(self):
        # Configura a interface para modo de cadastro
        self.btn_emprestar.setVisible(True)
        self.btn_editar.setVisible(False)
        self.btn_cancelar_edicao.setVisible(False)
        self.date_devolucao_prevista.setVisible(True)

        # RE-HABILITAR campos para novo empréstimo
        self.combo_ferramenta.setEnabled(True)  # Habilitado para cadastro
        self.combo_funcionario.setEnabled(True)  # Habilitado para cadastro
        self.date_devolucao_prevista.setEnabled(True)  # Habilitado

    def modo_edicao(self, emprestimo, todas_ferramentas=None):
        # Preencher ID interno
        self.id_atual = emprestimo["id"]

        ferramenta_id = emprestimo.get("ferramenta_id")
        funcionario_id = emprestimo.get("funcionario_id")

        # Limpar e preencher os combos normalmente
        if todas_ferramentas:
            self.combo_ferramenta.clear()
            for ferramenta in todas_ferramentas:
                disponivel_texto = "✅" if ferramenta["disponivel"] else "❌"
                self.combo_ferramenta.addItem(
                    f"{disponivel_texto} {ferramenta['nome']} (ID: {ferramenta['id']})",
                    ferramenta["id"],
                )

        # Encontrar e selecionar a ferramenta atual no combo
        if ferramenta_id:
            for index in range(self.combo_ferramenta.count()):
                if self.combo_ferramenta.itemData(index) == ferramenta_id:
                    self.combo_ferramenta.setCurrentIndex(index)
                    break

        # Encontrar e selecionar o funcionário atual no combo
        if funcionario_id:
            for index in range(self.combo_funcionario.count()):
                if self.combo_funcionario.itemData(index) == funcionario_id:
                    self.combo_funcionario.setCurrentIndex(index)
                    break

        # Preencher datas
        if emprestimo["data_devolucao_prevista"]:
            data_prevista = QDate.fromString(
                emprestimo["data_devolucao_prevista"][:10], "yyyy-MM-dd"
            )
            self.date_devolucao_prevista.setDate(data_prevista)

        # DESABILITAR campos que não podem ser editados
        self.combo_ferramenta.setEnabled(False)  # Não pode trocar ferramenta
        self.combo_funcionario.setEnabled(False)  # Não pode trocar funcionário

        # Data de devolução continua habilitada (pode editar)
        self.date_devolucao_prevista.setEnabled(True)

        # Configurar visibilidade dos botões
        self.btn_emprestar.setVisible(False)
        self.btn_editar.setVisible(True)
        self.btn_cancelar_edicao.setVisible(True)
        self.date_devolucao_prevista.setVisible(True)

        # Estilo para desabilitar
        self.combo_ferramenta.setStyleSheet("background-color: #f0f0f0; color: #666;")
        self.combo_funcionario.setStyleSheet("background-color: #f0f0f0; color: #666;")
        self.date_devolucao_prevista.setStyleSheet(
            "background-color: white; color: black;"
        )

    def mostrar_erro(self, mensagem):
        QMessageBox.critical(self, "❌ Erro", mensagem)

    def mostrar_sucesso(self, mensagem):
        QMessageBox.information(self, "✅ Sucesso", mensagem)

    def atualizar_combos(self, ferramentas_disponiveis, funcionarios):
        self.combo_ferramenta.clear()
        self.combo_funcionario.clear()

        if not ferramentas_disponiveis:
            self.combo_ferramenta.addItem("❌ Nenhuma ferramenta disponível", None)
        else:
            for ferramenta in ferramentas_disponiveis:
                self.combo_ferramenta.addItem(
                    f"🛠️ {ferramenta['nome']} (ID: {ferramenta['id']})", ferramenta["id"]
                )

        if not funcionarios:
            self.combo_funcionario.addItem("❌ Nenhum funcionário cadastrado", None)
        else:
            for funcionario in funcionarios:
                self.combo_funcionario.addItem(
                    f"👤 {funcionario['nome']} (ID: {funcionario['id']})",
                    funcionario["id"],
                )

    def preencher_tabela(self, emprestimos, on_editar_callback, on_devolver_callback):
        self.tabela.setRowCount(len(emprestimos))

        if not emprestimos:
            self.tabela.setRowCount(1)
            item = QTableWidgetItem("🎉 Nenhum empréstimo ativo no momento")
            item.setTextAlignment(Qt.AlignCenter)
            self.tabela.setItem(0, 0, item)
            self.tabela.setSpan(0, 0, 1, 7)
            return

        for row, emprestimo in enumerate(emprestimos):
            self.tabela.setItem(row, 0, QTableWidgetItem(str(emprestimo.get("id", ""))))
            self.tabela.setItem(
                row,
                1,
                QTableWidgetItem(f"🛠️ {emprestimo.get('ferramenta_nome', 'N/A')}"),
            )
            self.tabela.setItem(
                row,
                2,
                QTableWidgetItem(f"👤 {emprestimo.get('funcionario_nome', 'N/A')}"),
            )

            data_emprestimo = (
                emprestimo.get("data_emprestimo", "")[:10]
                if emprestimo.get("data_emprestimo")
                else "N/A"
            )
            data_devolucao = (
                emprestimo.get("data_devolucao_prevista", "")[:10]
                if emprestimo.get("data_devolucao_prevista")
                else "N/A"
            )

            self.tabela.setItem(row, 3, QTableWidgetItem(f"📅 {data_emprestimo}"))
            self.tabela.setItem(row, 4, QTableWidgetItem(f"⏰ {data_devolucao}"))

            status_item = QTableWidgetItem("✅ Ativo")
            status_item.setForeground(Qt.darkGreen)
            self.tabela.setItem(row, 5, status_item)

            btn_layout = QHBoxLayout()
            btn_widget = QWidget()
            btn_layout.setContentsMargins(5, 5, 5, 5)
            btn_layout.setSpacing(10)
            btn_layout.addStretch()

            btn_editar = QPushButton("Editar")
            btn_editar.setProperty("class", "secondary")
            btn_editar.setFixedSize(60, 35)
            btn_editar.setStyleSheet("font-size: 8pt; padding: 1px;")
            btn_editar.clicked.connect(
                lambda checked, e=emprestimo: on_editar_callback(e)
            )

            btn_devolver = QPushButton("Devolver")
            btn_devolver.setProperty("class", "success")
            btn_devolver.setFixedSize(60, 35)
            btn_devolver.setStyleSheet("font-size: 8pt; padding: 1px;")
            btn_devolver.clicked.connect(
                lambda checked, id=emprestimo["id"]: on_devolver_callback(id)
            )

            btn_layout.addWidget(btn_editar)
            btn_layout.addWidget(btn_devolver)
            btn_layout.addStretch()

            btn_widget.setLayout(btn_layout)
            self.tabela.setCellWidget(row, 6, btn_widget)

            self.tabela.setRowHeight(row, 55)
