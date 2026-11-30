from controller.status_controller import StatusController
from flask import Blueprint, request

status_bp = Blueprint('status', __name__, url_prefix='/status')

@status_bp.route('/crear', methods=['POST'])
def crear_status():
    datos = request.get_json(silent=True) or {}
    return StatusController.crear(datos)

@status_bp.route('/listar', methods=['GET'])
def listar_status():
    return StatusController.all()
    
@status_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_status(id):
    return StatusController.rastrear(id)

@status_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_status(id):
    datos = request.get_json(silent=True) or {}
    return StatusController.editar(datos, id=id)

@status_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_status(id):
    datos = request.get_json(silent=True) or {}
    return StatusController.eliminar(datos, id=id)