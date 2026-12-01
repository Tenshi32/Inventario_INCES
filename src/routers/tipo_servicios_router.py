from controller.tipo_servicios_controller import TipoServiciosController
from flask import Blueprint, request

tipo_servicios_bp = Blueprint('tipo_servicios', __name__, url_prefix='/tipo-servicios')

@tipo_servicios_bp.route('/crear', methods=['POST'])
def crear_tipo_servicio():
    datos = request.get_json(silent=True) or {}
    return TipoServiciosController.crear(datos)

@tipo_servicios_bp.route('/listar', methods=['GET'])
def listar_tipo_servicios():
    return TipoServiciosController.all()

@tipo_servicios_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_tipo_servicio(id):
    return TipoServiciosController.rastrear(id)

@tipo_servicios_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_tipo_servicio(id):
    datos = request.get_json(silent=True) or {}
    return TipoServiciosController.editar(datos, id=id)

@tipo_servicios_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_tipo_servicio(id):
    datos = request.get_json(silent=True) or {}
    return TipoServiciosController.eliminar(datos, id=id)