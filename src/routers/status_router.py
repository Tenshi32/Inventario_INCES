from controller.status_controller import StatusController
from flask import Blueprint, request

ctrl = StatusController()

status_bp = Blueprint('status', __name__, url_prefix='/status')

#EndPoint para listar
@status_bp.route('/listar', methods=['GET'])
def listar_status():
    return ctrl.all()

#EndPoint para Buscar 
@status_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_status(id):
    return ctrl.buscar(id)

#EndPoint para Crear
@status_bp.route('/crear', methods=['POST'])
def crear_status():
    datos = request.get_json(silent=True) or {}
    return ctrl.crear(datos)

#EndPoint para Cambiar el Estado
@status_bp.route('/estado/<int:id>', methods=['PUT'])
def estado_status(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.estado(id, datos)

#EndPoint para Actualizar
@status_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_status(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.editar(datos, id=id)

#EndPoint para Eliminar
@status_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_status(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.eliminar(datos, id=id)