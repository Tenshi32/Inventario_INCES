from model.marcas_model import MarcasModel
import random

class MarcasController:

    def all(self):
        return MarcasModel.get_all()

    def rastrear(self, id):
        if not id:
            return None
        return MarcasModel.get(id)

    def crear(self, datos):

        valores = [
            datos['marca'],
            1,
        ]

        retorno = MarcasModel.create(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "Registro Creado", "IdFila": retorno}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar la marca"}

    def editar(self, datos):
        valores = [
            datos['marca'],
            datos['id_marcas']
        ]
        retorno = MarcasModel.update(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la marca de id: " + datos['id_marcas']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def toggle(self, datos):
        valores = [
            datos['id_status'],
            datos['id_marcas']
        ]
        retorno = MarcasModel.toggle(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la marca de id: " + datos['id_marcas']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}
        