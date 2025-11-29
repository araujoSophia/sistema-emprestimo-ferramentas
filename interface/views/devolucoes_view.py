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
    QMessageBox,
    QHBoxLayout,
    QGroupBox,
)
from PyQt5.QtCore import Qt
from utils.helpers import Helpers


class DevolucoesView(QWidget):
    def __init__(self):
        super().__init__()
        self.controller = None
        self.initUI()

    def set_controller(self, controller):
        self.controller = controller

    def initUI(self):
        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)

        # Título
        titulo = Helpers.criar_label_titulo("🔄 Gerenciamento de Devoluções")
        layout.addWidget(titulo)

        # Grupo de devolução rápida
        grupo_devolucao = QGroupBox("Devolução Rápida")
        grupo_devolucao.setStyleSheet(
            """
            QGroupBox {
                font-weight: bold;
                border: 2px solid #27AE60;
                border-radius: 8px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px 0 5px;
                color: #27AE60;
            }
        """
        )

        form_layout = QFormLayout()
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setSpacing(10)

        self.combo_emprestimo = QComboBox()
        self.combo_emprestimo.setPlaceholderText(
            "Selecione um empréstimo para devolver..."
        )

        form_layout.addRow("Empréstimo:", self.combo_emprestimo)

        # Botão
        btn_layout = QHBoxLayout()
        self.btn_devolver = QPushButton("✅ Registrar Devolução")
        self.btn_devolver.setProperty("class", "success")

        btn_layout.addWidget(self.btn_devolver)
        btn_layout.addStretch()

        form_layout.addRow("", btn_layout)
        grupo_devolucao.setLayout(form_layout)
        layout.addWidget(grupo_devolucao)

        # Tabela de histórico
        layout.addWidget(Helpers.criar_label_subtitulo("📊 Histórico de Devoluções"))

        self.tabela = QTableWidget()
        self.tabela.setColumnCount(6)
        self.tabela.setHorizontalHeaderLabels(
            [
                "ID",
                "Ferramenta",
                "Funcionário",
                "Data Empréstimo",
                "Data Devolução",
                "Status",
            ]
        )
        self.tabela.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        layout.addWidget(self.tabela)

        self.setLayout(layout)

    def mostrar_erro(self, mensagem):
        QMessageBox.critical(self, "❌ Erro", mensagem)

    def mostrar_sucesso(self, mensagem):
        QMessageBox.information(self, "✅ Sucesso", mensagem)

    def atualizar_combo_emprestimos(self, emprestimos_ativos):
        self.combo_emprestimo.clear()

        if not emprestimos_ativos:
            self.combo_emprestimo.addItem(
                "🎉 Nenhum empréstimo ativo para devolver", None
            )
            self.btn_devolver.setEnabled(False)
        else:
            self.btn_devolver.setEnabled(True)
            for emprestimo in emprestimos_ativos:
                self.combo_emprestimo.addItem(
                    f"🛠️ {emprestimo['ferramenta_nome']} → 👤 {emprestimo['funcionario_nome']} (ID: {emprestimo['id']})",
                    emprestimo["id"],
                )

    def preencher_tabela(self, devolucoes):
        self.tabela.setRowCount(len(devolucoes))

        if not devolucoes:
            self.tabela.setRowCount(1)
            item = QTableWidgetItem("📝 Nenhuma devolução registrada no histórico")
            item.setTextAlignment(Qt.AlignCenter)
            self.tabela.setItem(0, 0, item)
            self.tabela.setSpan(0, 0, 1, 6)
            return

        for row, devolucao in enumerate(devolucoes):
            self.tabela.setItem(row, 0, QTableWidgetItem(str(devolucao["id"])))
            self.tabela.setItem(
                row, 1, QTableWidgetItem(f"🛠️ {devolucao['ferramenta_nome']}")
            )
            self.tabela.setItem(
                row, 2, QTableWidgetItem(f"👤 {devolucao['funcionario_nome']}")
            )

            data_emprestimo = (
                devolucao["data_emprestimo"][:10]
                if devolucao["data_emprestimo"]
                else "N/A"
            )
            data_devolucao = (
                devolucao["data_devolucao_real"][:10]
                if devolucao["data_devolucao_real"]
                else "N/A"
            )

            self.tabela.setItem(row, 3, QTableWidgetItem(f"📅 {data_emprestimo}"))
            self.tabela.setItem(row, 4, QTableWidgetItem(f"✅ {data_devolucao}"))

            status_item = QTableWidgetItem("Devolvido")
            status_item.setForeground(Qt.darkGreen)
            self.tabela.setItem(row, 5, status_item)
