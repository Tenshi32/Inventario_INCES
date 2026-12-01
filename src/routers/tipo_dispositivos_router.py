from controller.tipo_dispositivos_controller import TipoDispositivosController
from flask import Blueprint, request

tipo_dispositivos_bp = Blueprint('tipo_dispositivos', __name__, url_prefix='/tipo-dispositivos')

@tipo_dispositivos_bp.route('/crear', methods=['POST'])
def crear_tipo_dispositivo():
    datos = request.get_json(silent=True) or {}
    return TipoDispositivosController.crear(datos)

@tipo_dispositivos_bp.route('/listar', methods=['GET'])
def listar_tipo_dispositivos():
    return TipoDispositivosController.all()

@tipo_dispositivos_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_tipo_dispositivo(id):
    return TipoDispositivosController.rastrear(id)

@tipo_dispositivos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_tipo_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return TipoDispositivosController.editar(datos, id=id)

@tipo_dispositivos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_tipo_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return TipoDispositivosController.eliminar(datos, id=id)