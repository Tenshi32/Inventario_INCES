from controller.tipo_consumibles_controller import TipoConsumiblesController
from flask import Blueprint, request

tipo_consumibles_bp = Blueprint('tipo_consumibles', __name__, url_prefix='/tipo-consumibles')

@tipo_consumibles_bp.route('/crear', methods=['POST'])
def crear_tipo_consumible():
    datos = request.get_json(silent=True) or {}
    return TipoConsumiblesController.crear(datos)

@tipo_consumibles_bp.route('/listar', methods=['GET'])
def listar_tipo_consumibles():
    return TipoConsumiblesController.all()

@tipo_consumibles_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_tipo_consumible(id):
    return TipoConsumiblesController.rastrear(id)

@tipo_consumibles_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_tipo_consumible(id):
    datos = request.get_json(silent=True) or {}
    return TipoConsumiblesController.editar(datos, id=id)

@tipo_consumibles_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_tipo_consumible(id):
    datos = request.get_json(silent=True) or {}
    return TipoConsumiblesController.eliminar(datos, id=id)