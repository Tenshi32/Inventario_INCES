from model.usuarios_model import UsuariosModel
# from datetime import datetime
# import random
import re

class UsuariosController:

    def __init__(self):
        self.modelo = UsuariosModel()

    def listar(self, datos):
       
        offset = datos.get('offset', default=0, type=int)
        limit = datos.get('limit', default=5, type=int)
        search = datos.get('search', default="")
        # estado = datos.get('estado')
        # tipo = datos.get('tipo')
        
        return UsuariosModel.get_all_usuarios(offset, limit, search) 

    def validation_field(datos):
        
        # 1. Validar campos obligatorios
        campos_requeridos = [
        'cedula', 'nombre', 'apellido', 
        'correo', 'cargo', 'status'
        ]

        for campo in campos_requeridos:
            if campo not in datos or datos[campo] is None:
                return {"status": False, "mensaje": f"El campo obligatorio '{campo}' no está presente."}

        # 2. Sanitizar datos de texto (quitar espacios en blanco al inicio/final)
        for clave, valor in datos.items():
            if isinstance(valor, str):
                datos[clave] = valor.strip()

        # 3. Validar consistencias lógicas (Banderas "Si"/"No")

        # Validando expresiones regulares
        regCorreo = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        regID = r"^\d{7,8}$"
        regName = r"^[a-zA-ZáéíóúÁÉÍÓÚñÑüÜ\s]{2,60}$"
        regTlf = r"^(0412|0414|0424|0416|0426|02\d{2})-?\d{7}$"

        correo = datos['correo']
        if not re.match(regCorreo, correo):
            return {"status": False, "mensaje": "El formato del correo no es válido."}
        if not re.match(regID, datos['cedula']):
            return {"status": False, "mensaje": "El formato de la cédula no es válido. Debe contener entre 7 y 8 dígitos."}
        if not re.match(regName, datos['nombre']):
            return {"status": False, "mensaje": "El formato del nombre no es válido. Solo se permiten letras y espacios, con una longitud de 2 a 60 caracteres."}
        if not re.match(regName, datos['apellido']):
            return {"status": False, "mensaje": "El formato del apellido no es válido. Solo se permiten letras y espacios, con una longitud de 2 a 60 caracteres."} 
        if 'telefono' in datos and datos['telefono'] and not re.match(regTlf, datos['telefono']):
            return {"status": False, "mensaje": "El formato del teléfono no es válido. Debe comenzar con un código de área válido y contener 7 dígitos."}     

        return {"status": True}  #Validación exitosa
    # Lista de Campos para Crear o Editar Dispositivo en Orden
    def list_field(self, d):

        valores = [
            #Datos del Dispositivo
            d['cedula'],
            d['nombre'],
            d['apellido'],
            d['correo'],
            d['cargo'],
            d['telefono'],
            d['status_usuario'],
        ]
        
        return valores

    def crear(self, datos):
        info = UsuariosModel.get_usuario(datos['cedula'])

        if not info:
            return {"status": False, "mensaje": f"El usuario interno ya existe, con el siguiente nombre: {info['nombre']} {info['apellido']}"}
        else:
            validaciones = self.validation_field(datos)

            if not validaciones["status"]: 
                return validaciones
            else:
                valores = self.list_field(datos)        
                retorno = self.modelo.create_usuario(valores)

                if retorno is not None:
                    return {"status": True, "mensaje": "Empleado registrado: " + datos['nombre'] + " " + datos['apellido']}
                else:
                    return {"status": False, "mensaje": "No se pudo registrar el Empleado"}

    def existe(self, valor):
        resultado = self.get_usuario(self, valor)
         
        if resultado is None:
            return {"existe": False, "status": False}
        else:
            return {"existe": True, "status": True}

#   ***************************************
    @staticmethod
    def rastrear(id):
        if not id:
            return None
        return UsuariosModel.get_usuario(id)

    
    def all():
        return UsuariosModel.get_all_usuarios()
    
    
    # def __init__(self):
    #     self.modelo = UsuarioModel()

    # def all_usuarios(self):
    #     return self.modelo.get_all_usuarios()

    # def rastrear_usuario(self, id_usuario):
    #     if not id_usuario:
    #         return None
    #     return self.modelo.get_usuario(id_usuario)
    
    # def unico_usuarios(self, id_usuario):
    #     if not id_usuario:
    #         return None
    #     return self.modelo.get_usuario(id_usuario)

    # def crear_usuario(self, datos):

    #     if 'cedula' not in datos:
    #         return {"status": True, "mensaje": f"Usuario creado id: {datos['cedula']}"}

    #     valores = [
    #         datos['cedula'],
    #         datos['nombre'],
    #         datos['apellido'],
    #         datos['correo'],
    #         datos['cargo'],
    #         datos['telefono'],
    #         datos['status'],
    #     ]

    #     retorno = self.modelo.create_usuario(valores)

    #     if retorno is not None:
    #         return {"status": True, "mensaje": f"Usuario creado con la cedula: V-{datos['cedula']}"}
    #     else:
    #         return {"status": False, "mensaje": "No se pudo crear el usuario"}

    # def editar_usuario(self, datos):

    #     if 'cedula' not in datos:
    #         return {"status": True, "mensaje": f"Usuario creado id: {datos['cedula']}"}

    #     valores = [
    #         datos['cedula'],
    #         datos['nombre'],
    #         datos['apellido'],
    #         datos['correo'],
    #         datos['cargo'],
    #         datos['telefono'],
    #         datos['status'],
    #         datos['cedula'],
    #     ]

    #     retorno = self.modelo.update_usuario(valores)

    #     if retorno is not None:
    #         return {"status": True, "mensaje": f"Usuario editado con la cedula: V-{datos['cedula']}"}
    #     else:
    #         return {"status": False, "mensaje": "No se pudo editar el usuario"}

    # def toggle_usuario(self, datos):
        # valores = [
        #     datos['status'],
        #     datos['cedula'],
        # ]
        # retorno = self.modelo.toggle_usuario(valores)

        # if retorno is not None:
        #     return {"status": True, "mensaje": "Estado actualizado"}
        # return {"status": False, "mensaje": "No se pudo actualizar el estado"}