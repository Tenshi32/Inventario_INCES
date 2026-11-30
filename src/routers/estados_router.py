from controller.estados_controller import EstadosController
from flask import Blueprint, request
    
estados_bp = Blueprint('estados', __name__, url_prefix='/estados')

@estados_bp.route('/crear', methods=['POST'])
def crear_estado():
    datos = request.get_json(silent=True) or {}
    return EstadosController.crear(datos)

@estados_bp.route('/listar', methods=['GET'])
def listar_estados():
    return EstadosController.all()

@estados_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_estado(id):
    return EstadosController.rastrear(id)

@estados_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_estado(id):
    datos = request.get_json(silent=True) or {}
    return EstadosController.editar(datos, id=id)

@estados_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_estado(id):
    datos = request.get_json(silent=True) or {}
    return EstadosController.eliminar(datos, id=id)