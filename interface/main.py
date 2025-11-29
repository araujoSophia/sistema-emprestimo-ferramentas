import sys
import os

# Adiciona o diretório pai ao path para importar o módulo interface
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtGui import QIcon

from controllers.tela_principal import TelaPrincipalController
from services.api_service import ApiService
from styles.styles import Styles


def main():
    app = QApplication(sys.argv)

    # Aplica os estilos
    Styles.aplicar_estilo(app)

    # Verifica se API está rodando
    api_service = ApiService()
    if not api_service.verificar_conexao():
        QMessageBox.critical(
            None,
            "Erro",
            "❌ API não está rodando!\n\n"
            "Para usar o sistema:\n"
            "1. Abra outro terminal\n"
            "2. Execute: python run.py\n"
            "3. Depois execute esta interface novamente",
        )
        return

    # Cria e mostrar tela principal
    controller = TelaPrincipalController()
    controller.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
