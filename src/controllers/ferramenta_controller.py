from flask_restful import Resource, reqparse
from src.services.ferramenta_service import FerramentaService


class FerramentaResource(Resource):
    def __init__(self):
        self.service = FerramentaService()
        super().__init__()

    def get(self, id=None):
        if id:
            ferramenta = self.service.buscar_por_id(id)
            if ferramenta:
                return ferramenta, 200
            return {"message": "Ferramenta não encontrada"}, 404
        else:
            ferramentas = self.service.listar_todas()
            return ferramentas, 200

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument("nome", type=str, required=True, help="Nome é obrigatório")
        parser.add_argument("descricao", type=str, default="")
        parser.add_argument(
            "quantidade_total",
            type=int,
            required=True,
            help="Quantidade total é obrigatória",
        )

        args = parser.parse_args()

        success, message = self.service.cadastrar(
            args["nome"], args["descricao"], args["quantidade_total"]
        )

        if success:
            return {"message": message}, 201
        else:
            return {"message": message}, 400

    def put(self, id):
        parser = reqparse.RequestParser()
        parser.add_argument("nome", type=str)
        parser.add_argument("descricao", type=str)
        parser.add_argument("quantidade_total", type=int)
        parser.add_argument("disponivel", type=bool)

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
