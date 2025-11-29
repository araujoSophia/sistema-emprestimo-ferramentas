from PyQt5.QtWidgets import QMainWindow, QTabWidget, QStatusBar


class TelaPrincipalView(QMainWindow):
    def __init__(self):
        super().__init__()
        self.tabs = None
        self.initUI()

    def initUI(self):
        self.setWindowTitle("🔧 Sistema de Empréstimo de Ferramentas")
        # self.setGeometry(100, 100, 1200, 800)
        self.setGeometry(100, 100, 1400, 800)
        self.setMinimumSize(1200, 700)

        # Centralizar na tela
        self.center()

        # Widget central com abas
        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Barra de status
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("✅ Conectado à API - Sistema pronto")

    def center(self):
        """Centraliza a janela na tela"""
        frame_geometry = self.frameGeometry()
        screen_center = self.screen().availableGeometry().center()
        frame_geometry.moveCenter(screen_center)
        self.move(frame_geometry.topLeft())
