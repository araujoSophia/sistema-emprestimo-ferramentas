from flask_restful import Api
from src.controllers.ferramenta_controller import FerramentaResource
from src.controllers.funcionario_controller import FuncionarioResource
from src.controllers.emprestimo_controller import EmprestimoResource
from src.controllers.devolucao_controller import DevolucaoResource


def configurar_rotas(api):
    api.add_resource(FerramentaResource, "/ferramentas", "/ferramentas/<int:id>")
    api.add_resource(FuncionarioResource, "/funcionarios", "/funcionarios/<int:id>")
    api.add_resource(EmprestimoResource, "/emprestimos", "/emprestimos/<int:id>")
    api.add_resource(
        DevolucaoResource, "/devolucoes", "/devolucoes/<int:emprestimo_id>"
    )
