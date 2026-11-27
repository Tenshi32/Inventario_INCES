from flask import Blueprint, request
from controller.dependencias_controller import DependenciasController
# Agrupa todas las rutas bajo el prefijo /dependencia
dependencias_bp = Blueprint('dependencias', __name__, url_prefix='/dependencia')

@dependencias_bp.route('/crear', methods=['POST'])
def crear_dependencia():
    datos = request.get_json(silent=True) or {}
    return DependenciasController.crear(datos)

@dependencias_bp.route('/listar', methods=['GET'])
def listar_dependencias():
    return DependenciasController.all()

@dependencias_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_dependencia(id):
    return DependenciasController.rastrear(id)

@dependencias_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_dependencia(id):
    datos = request.get_json(silent=True) or {}
    return DependenciasController.editar(datos, id=id)

@dependencias_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_dependencia(id):
    datos = request.get_json(silent=True) or {}
    return DependenciasController.eliminar(datos, id=id)