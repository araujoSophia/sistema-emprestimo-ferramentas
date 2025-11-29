from flask_restful import Resource
from src.services.devolucao_service import DevolucaoService


class DevolucaoResource(Resource):
    def __init__(self):
        self.service = DevolucaoService()
        super().__init__()

    def put(self, emprestimo_id):
        success, message = self.service.registrar_devolucao(emprestimo_id)

        if success:
            return {"message": message}, 200
        else:
            return {"message": message}, 400

    def get(self, emprestimo_id=None):
        if emprestimo_id:
            # Busca devolução específica
            devolucao = self.service.buscar_devolucao_por_id(emprestimo_id)
            if devolucao:
                return devolucao, 200
            return {"message": "Devolução não encontrada"}, 404
        else:
            # Lista todas as devoluções
            devolucoes = self.service.listar_devolucoes()
            return devolucoes, 200
