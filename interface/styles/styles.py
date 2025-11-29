from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt


class Styles:
    # Cores
    PRIMARY_COLOR = "#2E86AB"  # Azul profissional
    SECONDARY_COLOR = "#A23B72"  # Roxo
    SUCCESS_COLOR = "#27AE60"  # Verde
    DANGER_COLOR = "#E74C3C"  # Vermelho
    WARNING_COLOR = "#F39C12"  # Laranja
    LIGHT_COLOR = "#ECF0F1"  # Cinza claro
    DARK_COLOR = "#2C3E50"  # Azul escuro

    # Fontes
    @staticmethod
    def font_titulo(tamanho=16, bold=True):
        font = QFont()
        font.setPointSize(tamanho)
        font.setBold(bold)
        return font

    @staticmethod
    def font_normal(tamanho=10):
        font = QFont()
        font.setPointSize(tamanho)
        return font

    @staticmethod
    def font_botao(tamanho=11, bold=True):
        font = QFont()
        font.setPointSize(tamanho)
        font.setBold(bold)
        return font

    # CSS Styles
    CSS_MAIN = f"""
    QMainWindow {{
        background-color: {LIGHT_COLOR};
        color: {DARK_COLOR};
    }}
    
    QTabWidget::pane {{
        border: 1px solid #BDC3C7;
        background-color: white;
        border-radius: 4px;
    }}
    
    QTabWidget::tab-bar {{
        alignment: center;
    }}
    
   QTabBar::tab {{
        background-color: #ECF0F1;
        color: #2C3E50;
        padding: 8px 16px;
        margin-right: 2px;
        border-top-left-radius: 6px;
        border-top-right-radius: 6px;
        font-weight: bold;
        font-size: 11px;
    }}
    
    QTabBar::tab:selected {{
        background-color: {PRIMARY_COLOR};
        color: white;
    }}
    
    QTabBar::tab:hover:!selected {{
        background-color: #95A5A6;
        color: white;
    }}
    """

    CSS_BOTOES = f"""
    QPushButton {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border: none;
        padding: 8px 16px;
        border-radius: 4px;
        font-weight: bold;
        min-width: 120px;
    }}

    QPushButton:hover {{
        background-color: #1F6A8A;
    }}

    QPushButton:pressed {{
        background-color: #184E68;
    }}

    QPushButton:disabled {{
        background-color: #BDC3C7;
        color: white;
    }}

    /* Botão secundário */
    QPushButton.secondary {{
        background-color: {SECONDARY_COLOR};
    }}

    QPushButton.secondary:hover {{
        background-color: #8A2B5D;
    }}

    /* Botão sucesso */
    QPushButton.success {{
        background-color: {SUCCESS_COLOR};
    }}

    QPushButton.success:hover {{
        background-color: #219653;
    }}

    /* Botão perigo */
    QPushButton.danger {{
        background-color: {DANGER_COLOR};
    }}

    QPushButton.danger:hover {{
        background-color: #CB4335;
    }}
    """

    CSS_FORMULARIOS = f"""
    QLineEdit, QTextEdit, QComboBox {{
        border: 2px solid #BDC3C7;
        border-radius: 4px;
        padding: 6px;
        background-color: white;
        font-size: 10pt;
        color: #2C3E50;
    }}
    
    QLineEdit:focus, QTextEdit:focus, QComboBox:focus {{
        border-color: {PRIMARY_COLOR};
    }}
    
    QComboBox::drop-down {{
        border: none;
    }}
    
    QComboBox::down-arrow {{
        image: none;
        border-left: 5px solid transparent;
        border-right: 5px solid transparent;
        border-top: 5px solid {DARK_COLOR};
        width: 0px;
        height: 0px;
    }}
    
    QTextEdit {{
        min-height: 60px;
        color: #2C3E50;
    }}
    """

    CSS_TABELAS = f"""
    QTableWidget {{
        background-color: white;
        border: 1px solid #BDC3C7;
        border-radius: 4px;
        gridline-color: #BDC3C7;
        font-size: 9pt;
    }}
    
    QTableWidget::item {{
        padding: 6px;
        border-bottom: 1px solid #ECF0F1;
    }}
    
    QTableWidget::item:selected {{
        background-color: {PRIMARY_COLOR};
        color: white;
    }}
    
    QHeaderView::section {{
        background-color: {DARK_COLOR};
        color: white;
        padding: 8px;
        border: none;
        font-weight: bold;
    }}
    
    QTableCornerButton::section {{
        background-color: {DARK_COLOR};
        border: none;
    }}
    """

    CSS_LABELS = f"""
    QLabel {{
        color: {DARK_COLOR};
        font-weight: bold;
    }}
    
    QLabel.titulo {{
        font-size: 14pt;
        color: {PRIMARY_COLOR};
        padding: 10px 0px;
    }}
    
    QLabel.subtitulo {{
        font-size: 11pt;
        color: {SECONDARY_COLOR};
        padding: 8px 0px;
    }}
    """

    @staticmethod
    def aplicar_estilo(app):
        """Aplica todos os estilos à aplicação"""
        estilo_completo = (
            Styles.CSS_MAIN
            + Styles.CSS_BOTOES
            + Styles.CSS_FORMULARIOS
            + Styles.CSS_TABELAS
            + Styles.CSS_LABELS
        )
        app.setStyleSheet(estilo_completo)
