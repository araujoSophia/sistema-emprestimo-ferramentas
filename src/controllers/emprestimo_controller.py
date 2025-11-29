from flask_restful import Resource, reqparse
from src.services.emprestimo_service import EmprestimoService


class EmprestimoResource(Resource):
    def __init__(self):
        self.service = EmprestimoService()
        super().__init__()

    def get(self, id=None):
        # SELEÇÃO - Lista todos os empréstimos ou um específico
        if id:
            emprestimo = self.service.buscar_por_id(id)
            if emprestimo:
                return emprestimo, 200
            return {"message": "Empréstimo não encontrado"}, 404
        else:
            emprestimos = self.service.listar_todos()
            return emprestimos, 200

    def post(self):
        # CADASTRO - Registra novo empréstimo
        parser = reqparse.RequestParser()
        parser.add_argument(
            "ferramenta_id",
            type=int,
            required=True,
            help="ID da ferramenta é obrigatório",
        )
        parser.add_argument(
            "funcionario_id",
            type=int,
            required=True,
            help="ID do funcionário é obrigatório",
        )

        parser.add_argument(
            "data_devolucao_prevista",
            type=str,
            required=True,
            help="Data de devolução prevista é obrigatória",
        )

        args = parser.parse_args()

        success, message = self.service.registrar(
            args["ferramenta_id"],
            args["funcionario_id"],
            args["data_devolucao_prevista"],
        )

        if success:
            return {"message": message}, 201
        else:
            return {"message": message}, 400

    def put(self, id):
        # EDIÇÃO - Atualiza empréstimo existente
        parser = reqparse.RequestParser()
        parser.add_argument(
            "data_devolucao_prevista",
            type=str,
            required=True,
            help="Data de devolução prevista é obrigatória",
        )

        args = parser.parse_args()

        success, message = self.service.editar(id, args)

        if success:
            return {"message": message}, 200
        else:
            return {"message": message}, 400

    def delete(self, id):
        # EXCLUSÃO - Remove empréstimo
        success, message = self.service.excluir(id)

        if success:
            return {"message": message}, 200
        else:
            return {"message": message}, 400
