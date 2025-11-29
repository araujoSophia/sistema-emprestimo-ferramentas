from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt


class Helpers:
    @staticmethod
    @staticmethod
    def criar_label_titulo(texto, parent=None):
        label = QLabel(texto, parent)
        label.setProperty("class", "titulo")
        label.setAlignment(Qt.AlignCenter)
        label.setStyleSheet(
            """
            QLabel {
                font-size: 18pt;
                font-weight: bold;
                color: #2E86AB;  /* Cor sólida em vez de gradiente */
                padding: 15px 0px;
                border-bottom: 2px solid #BDC3C7;
                margin-bottom: 10px;
            }
        """
        )
        return label

    @staticmethod
    def criar_label_subtitulo(texto, parent=None):
        label = QLabel(texto, parent)
        label.setProperty("class", "subtitulo")
        label.setStyleSheet(
            """
            QLabel {
                font-size: 12pt;
                font-weight: bold;
                color: #2E86AB;
                padding: 8px 0px;
                background-color: #ECF0F1;
                border-radius: 4px;
                padding-left: 10px;
            }
        """
        )
        return label
