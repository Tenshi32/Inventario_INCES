from controller.tipo_dispositivos_controller import TipoDispositivosController
from flask import Blueprint, request

ctrl = TipoDispositivosController()

tipo_dispositivos_bp = Blueprint('tipo_dispositivos', __name__, url_prefix='/tipo_dispositivos')

@tipo_dispositivos_bp.route('/listar', methods=['GET'])
def listar_tipo_dispositivos():
    return ctrl.all()

@tipo_dispositivos_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_tipo_dispositivo(id):
    return ctrl.buscar(id)

@tipo_dispositivos_bp.route('/crear', methods=['POST'])
def crear_tipo_dispositivo():
    datos = request.get_json(silent=True) or {}
    return ctrl.crear(datos)

#EndPoint para Cambiar el Estado
@tipo_dispositivos_bp.route('/estado/<int:id>', methods=['PUT'])
def estado_tipo_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.estado(datos, id=id)

@tipo_dispositivos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_tipo_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.editar(datos, id=id)

@tipo_dispositivos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_tipo_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.eliminar(id=id)