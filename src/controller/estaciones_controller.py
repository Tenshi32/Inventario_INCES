from model.estaciones_model import EstacionTrabajoModel
from controller.hardware_controller import HardwareController
from controller.software_controller import SoftwareController
import random

class EstacionesController:

    def all(self):
        return EstacionTrabajoModel.get_all()

    def rastrear(self, id):
        if not id:
            return None
        return EstacionTrabajoModel.get(id)

    def crear(self, datos):
        
        controllerHardware = HardwareController()
        controllerSoftware = SoftwareController()

        datos['id_estacion'] = str(random.randint(10**5, 10**10 - 1))

        datos['en_red'] = "No"

        if 'id_hardware' not in datos: 
            datos['id_hardware'] = datos['id_estacion'] 
            datos['id_softwares'] = datos['id_estacion'] 

        Hardware = controllerHardware.crear(datos)
        Software = controllerSoftware.crear(datos)

        if Hardware is not None and Software is not None:
            
            valores = [
                #Datos del Switche
                datos['id_estacion'],
                datos['id_usuario'],
                datos['id_hardware'],
                datos['id_softwares'],
                datos['en_red'],
                "",
            ]

            retorno = EstacionTrabajoModel.create(valores)

            if retorno is not None:

                return {"status": True, "mensaje": "Registro creado id: " + datos['id_estacion']}
            
            else:

                return {"status": False, "mensaje": "No se pudo guardar el registro"}

    def editar(self, datos, id=None):

        controllerHardware = HardwareController()
        controllerSoftware = SoftwareController()

        Hardware = controllerHardware.Edit_hardware(datos)
        Software = controllerSoftware.Edit_software(datos)
       
        if Hardware is not None and Software is not None:
            
            valores = [
                #Datos del Switche
                datos['id_usuario'],
                datos['created'],
            ]

            retorno = EstacionTrabajoModel.update(valores)

            if retorno is not None:

                return {"status": True, "mensaje": "se edito el estacion de id: " + datos['created']}
            
            else:

                return {"status": False, "mensaje": "No se pudo guardar el registro"}

        # eliminar dispositivo
    
    def eliminar(self, datos):

        valores = [
            datos['id_dispositivo']
        ]

        retorno = EstacionTrabajoModel.delete(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se eliminó la estacion de id: " + datos['id_dispositivo']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}