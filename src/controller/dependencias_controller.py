from model.dependencias_model import DependenciasModel

class DependenciasController:
    
    @staticmethod
    def validation_field(datos):
        
        # 1. Validar campos obligatorios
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

    @staticmethod
    def crear(datos):
         
        valores = [
            datos['dependencia'],
            datos['estado_dependencia'],
            datos['id_piso'],
            datos['codigo'],
            1,
        ]
         
        retorno = DependenciasModel.create_dependencia(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "Registro creado id: " + datos['codigo']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}
    
    @staticmethod
    def all():
        return DependenciasModel.get_all_dependencias()
    
    @staticmethod
    def rastrear(id):
        if not id:
            return None
        return DependenciasModel.get_dependencia(id)

    @staticmethod
    def editar(datos):
        valores = [
            datos['dependencia'],
            datos['estado_dependencia'],
            datos['id_piso'],
            datos['codigo'],
            datos['id_dependencia'],
        ]
        retorno = DependenciasModel.update_dependencia(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se edito la dependencia de id: " + datos['codigo']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}
    
    @staticmethod   
    def eliminar(datos):

        valores = [
            datos['id_status'],
            datos['id_dependencia'],
        ]
        retorno = DependenciasModel.toggle_dependencia(valores)

        if retorno is not None:

            return {"status": True, "mensaje": "se elimino la dependencia de id: " + datos['id_dependencia']}
        
        else:

            return {"status": False, "mensaje": "No se pudo guardar el registro"}