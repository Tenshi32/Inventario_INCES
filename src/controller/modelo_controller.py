from model.modelos_model import ModelosModel

class ModelosController:

    def __init__(self):
        # Instantiate the model here (lazy DB connection inside model)
        self.modelo = ModelosModel()

    def all(self):
        return self.modelo.get_all()
    
    def rastrear(self, id):
        return self.modelo.get_modelos_for_marca(id)

    def buscar(self, id):
        if not id:
            return None
        return self.modelo.get(id)

    def crear(self, datos):

        datos['estado'] = 1

        valores = [
            datos['marca_modelo'],
            datos['modelo'],
            datos['estado'],
        ]
        retorno = self.modelo.create(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "Registro Creado", "IdFila": retorno}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}
      
    def estado(self, datos, id):
        valores = [
            datos['id_status'],
            id
        ]
        retorno = self.modelo.status(valores)
    
        if retorno is not None:
    
            return {"status": True, "mensaje": "se edito el modelo de id: " + str(id)}

        else:
    
            return {"status": False, "mensaje": "No se pudo guardar el registro"}
            
    def editar(self, datos, id):
        valores = [
            datos['marca_modelo'],
            datos['modelo'],
            id
        ]
        retorno = self.modelo.update(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito el modelo de id: " + str(id)}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def eliminar(self, id):

        retorno = self.modelo.delete(id)

        if retorno is not None:

            return {"status": True, "mensaje": "se elimino el modelo de id: " + str(id)}
        
        else:

            return {"status": False, "mensaje": "No se pudo eliminar el registro"}