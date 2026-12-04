from model.dispositivos_model import DispositivosModel
from report.ListDevice import ReportList
from controller.marcas_controller import MarcasController
from controller.modelo_controller import ModelosController

class DispositivosController:

    def __init__(self):
        # Instantiate the model here (lazy DB connection inside model)
        self.modelo = DispositivosModel()
    
    #buscador todos los dispositivos
    def listar(self, datos):

        offset = datos.get('offset', default=0, type=int)
        limit = datos.get('limit', default=5, type=int)
        search = datos.get('search', default="")
        tipo = datos.get('tipo')
        
        return self.modelo.get_all_device(offset, limit, search, tipo)

    def lista_device_report(self, datos):
        print(datos)
        tipo_dispositivo = str(datos.get('tipo_dispositivo_reporte'))
        status = str(datos.get('status_reporte')) 
        marca = str(datos.get('marca_producto_reporte'))
        modelo = str(0)

        filtros=[f"Tipo: {tipo_dispositivo}", f"Status: {status}", f"Marca: {marca}", f"Modelo: {modelo}"]

        respuesta = self.modelo.get_all_device_report(tipo_dispositivo, status, marca, modelo)
        print(respuesta)
        return ReportList(respuesta, filtros)

    def listar_metricas(self):

        return self.modelo.get_all_metricas()

    #buscador dispositivos especifico por id
    def buscar(self, id):
        if not id:
            return None
        return self.modelo.get_device(id)
    
    #buscador dispositivos especifico por id y tipo de categoria
    def rastrear(self, id, EstTrabajo):
        if not id:
            return None
        return self.modelo.rastrear_dispositivo_est_trabajo(id, EstTrabajo)

    #buscador si existe dispositivo por tipo de categoria y valor (codigo o serial)
    def existe(self, tipo_dispositivo, valor):
        resultado = self.modelo.get_dispositivo_if_exist(tipo_dispositivo, valor)
         
        if resultado is None:
            return {"existe": False, "status": False}
        else:
            return {"existe": True, "status": True}

    #Validacion de Campos para Crear o Editar Dispositivo
    def validation_field(self, datos):

        campos_requeridos = [
        'posee_marca', 'posee_modelo', 'tipo_dispositivo', 
        'posee_serial', 'status'
        ]

        for campo in campos_requeridos:
            if campo not in datos or datos[campo] is None:
                return {"status": False, "mensaje": f"El campo obligatorio '{campo}' no está presente."}

        # 2. Sanitizar datos de texto (quitar espacios en blanco al inicio/final)
        for clave, valor in datos.items():
            if isinstance(valor, str):
                datos[clave] = valor.strip()

        # 3. Validar consistencias lógicas (Banderas "Si"/"No")

        # Validar Marca
        if datos['posee_marca'] not in ["Si", "No"]:
            return {"status": False, "mensaje": "El campo 'posee_marca' debe ser 'Si' o 'No'."}
        if datos['posee_marca'] == "Si" and (not datos['marca_producto']):
            return {"status": False, "mensaje": "Indicó que posee marca, pero no seleccionó una marca válida."}
        
        # Validar Modelo
        if datos['posee_modelo'] not in ["Si", "No"]:
            return {"status": False, "mensaje": "El campo 'posee_modelo' debe ser 'Si' o 'No'."}
        if datos['posee_modelo'] == "Si" and (not datos['modelo_producto']):
            return {"status": False, "mensaje": "Indicó que posee modelo, pero no seleccionó un modelo válido."}
        
        # Validar Serial
        if datos['posee_serial'] not in ["Si", "No"]:
            return {"status": False, "mensaje": "El campo 'posee_serial' debe ser 'Si' o 'No'."}
        if datos['posee_serial'] == "Si" and not datos['serial_producto']:
            return {"status": False, "mensaje": "Indicó que posee serial, pero el valor del serial está vacío."}
        elif datos['posee_serial'] == "No":
            datos['serial_producto'] = "S/N"

        datos['posee_codigo'] = "No" if datos['cd_dispositivo'] == "" else "Si"
        datos['marca_producto'] = "1" if datos['posee_marca'] == "No" else datos['marca_producto']
        datos['modelo_producto'] = "1" if datos['posee_modelo'] == "No" else datos['modelo_producto']

        return {"status": True}  #Validación exitosa
    
    #Validacion de Marcas y Modelo 
    def validation_marca_modelo(self, datos):
        marcas = MarcasController()
        modelos = ModelosController()

        ReponseMarca = marcas.crear(datos)
        if ReponseMarca is not None: 
            datos["marca_modelo"] = ReponseMarca["IdFila"]
            datos["marca_producto"] = ReponseMarca["IdFila"]

        ReponseModelo = modelos.crear(datos)
        if ReponseModelo is not None: 
            datos["modelo_producto"] = ReponseModelo["IdFila"]
    
    # Lista de Campos para Crear o Editar Dispositivo en Orden
    def list_field(self, d):

        valores = [
            #Datos del Dispositivo
            d['posee_codigo'],
            d['cd_dispositivo'],
            d['posee_marca'],
            d['posee_modelo'],
            d['marca_producto'],
            d['modelo_producto'],
            d['id_tipo_dispositivo'],
            d['posee_serial'],
            d['serial_producto'],
            d['descripcion_general'],
            d['observaciones_tecnicas'],
            d['status'],
        ]
        
        return valores

    # crear dispositivo
    def crear(self, datos):

        validaciones = self.validation_field(datos)
        
        if not validaciones["status"]:
            
            return validaciones
        
        else:

            self.validation_marca_modelo(datos)
            
            valores = self.list_field(datos)
            
            retorno = self.modelo.create_device(valores)
            
            if retorno is not None:

                return {"status": True, "mensaje": "Registro creado el dispositivo de id: " + str(retorno['id_dispositivo']), "retorno": retorno}
            else:
                return {"status": False, "mensaje": "No se pudo guardar el registro"}
    
    # editar dispositivo
    def editar(self, datos, id):

        datos['id_dispositivo'] = str(id)

        validaciones = self.validation_field(datos)
        
        if not validaciones["status"]:
            
            return validaciones
        
        else:
            self.validation_marca_modelo(datos)
            valores = self.list_field(datos)
            retorno = self.modelo.update_device(valores, id)
        if retorno is not None:
            return {"status": True, "mensaje": "se edito el dispositivo de id: " + id, "retorno": retorno}
        else:
            return {"status": False, "mensaje": "No se pudo guardar el registro"}
    
    # cambiar estado dispositivo
    def estado(self, datos, id):

        print(datos)

        valores = [
            datos,
            id,
        ]
        retorno = self.modelo.status_device(valores)
        print(retorno)
        if retorno is not None:
            status_device = 'Inoperativo' if datos == 2 else ('Operativo' if datos == 1 else 'Dañado')

            return {"status": True, "mensaje": "se cambio el estado a "+ status_device +" del dispositivo de id: " + str(id), "retorno": retorno}
        else:
            return {"status": False, "mensaje": "No se pudo guardar el registro"}
    
    # eliminar dispositivo
    def eliminar(self, id):
        retorno = self.modelo.delete_device(id)
        if retorno is not None:
            return {"status": True, "mensaje": "se eliminó el dispositivo de id: " + str(id)}
        else:
            return {"status": False, "mensaje": "No se pudo guardar el registro"}
