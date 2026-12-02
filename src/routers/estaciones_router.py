from flask import Blueprint, request
from controller.estaciones_controller import EstacionesController 
# Agrupa todas las rutas bajo el prefijo /estacion
estaciones_bp = Blueprint('estaciones', __name__, url_prefix='/estacion')

@estaciones_bp.route('/crear', methods=['POST'])
def crear_estacion():
    datos = request.get_json(silent=True) or {}
    return EstacionesController.crear(datos)

@estaciones_bp.route('/listar', methods=['GET'])
def listar_estaciones():
    return EstacionesController.all()

@estaciones_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_estacion(id):
    return EstacionesController.rastrear(id)

@estaciones_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_estacion(id):
    datos = request.get_json(silent=True) or {}
    return EstacionesController.editar(datos, id=id)

@estaciones_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_estacion(id):
    datos = request.get_json(silent=True) or {}
    return EstacionesController.eliminar(datos, id=id)