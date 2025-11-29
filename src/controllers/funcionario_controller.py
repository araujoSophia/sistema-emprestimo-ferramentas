from flask_restful import Resource, reqparse
from src.services.funcionario_service import FuncionarioService


class FuncionarioResource(Resource):
    def __init__(self):
        self.service = FuncionarioService()
        super().__init__()

    def get(self, id=None):
        if id:
            funcionario = self.service.buscar_por_id(id)
            if funcionario:
                return funcionario, 200
            return {"message": "Funcionário não encontrado"}, 404
        else:
            # Uso de LISTA
            funcionarios = self.service.listar_todos()
            return funcionarios, 200

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("nome", type=str, required=True, help="Nome é obrigatório")
        parser.add_argument(
            "matricula", type=str, required=True, help="Matrícula é obrigatória"
        )
        parser.add_argument("departamento", type=str, default="")

        args = parser.parse_args()

        success, message = self.service.cadastrar(
            args["nome"], args["matricula"], args["departamento"]
        )

        if success:
            return {"message": message}, 201
        else:
            return {"message": message}, 400

    def put(self, id):
        parser = reqparse.RequestParser()
        parser.add_argument("nome", type=str)
        parser.add_argument("matricula", type=str)
        parser.add_argument("departamento", type=str)

        args = parser.parse_args()

        success, message = self.service.editar(id, args)

        if success:
            return {"message": message}, 200
        else:
            return {"message": message}, 400

    def delete(self, id):
        success, message = self.service.excluir(id)

        if success:
            return {"message": message}, 200
        else:
            return {"message": message}, 400
