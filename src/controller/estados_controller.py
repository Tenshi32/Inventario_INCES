from model.estado_model import EstadosModel

class EstadosController:

    def all(self):
        return EstadosModel.get_all()

    def rastrear(self, id):
        if not id:
            return None
        return EstadosModel.get(id)

    def crear(self, datos):

        valores = [
            datos['estado'],
        ]

        retorno = EstadosModel.create(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "Registro creado: " + datos['estado']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def editar(self, datos):
        valores = [
            datos['estado'],
            datos['id_estado']
        ]
        retorno = EstadosModel.update(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la estado de id: " + datos['id_estado']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def toggle(self, datos):
        valores = [
            datos['id_status'],
            datos['id_estado']
        ]
        retorno = EstadosModel.toggle(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la estado de id: " + datos['id_estado']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}
        