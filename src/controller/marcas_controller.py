from model.marcas_model import MarcasModel

class MarcasController:

    def __init__(self):
        # Instantiate the model here (lazy DB connection inside model)
        self.modelo = MarcasModel()
    
    def all(self):
        return self.modelo.get_all()

    def buscar(self, id):
        if not id:
            return None
        return self.modelo.get(id)
    
    def rastrear(self, text):
        if not text:
            return None
        return self.modelo.get_text(text)

    def crear(self, datos):

        datos['estado'] = 1

        valores = [
            datos['marca'],
            datos['estado'],
        ]

        retorno = self.modelo.create(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "Registro Creado", "IdFila": retorno}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar la marca"}

    def estado(self, datos, id):
            
            valores = [
                datos['id_status'],
                id
            ]

            retorno = self.modelo.toggle(valores)
    
            if retorno is not None:
    
                return {"status": True, "mensaje": "se edito la marca de id: " + str(id)}
            
            else:
    
                return {"status": False, "mensaje": "No se pudo guardar el registro"}
            
    def editar(self, datos, id):

        valores = [
            datos['marca'],
            id
        ]

        retorno = self.modelo.update(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la marca de id: " + str(id)}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def eliminar(self, id):
        
        retorno = self.modelo.delete(id)

        if retorno is not None:

            return {"status": True, "mensaje": "se elimino la marca de id: " + str(id)}
        
        else:

            return {"status": False, "mensaje": "No se pudo eliminar el registro"}