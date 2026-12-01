from controller.modelo_controller import ModelosController      
from flask import Blueprint, jsonify, request

ctrl = ModelosController()

modelos_bp = Blueprint('modelos', __name__, url_prefix='/modelos')

#EndPoint para listar
@modelos_bp.route('/listar', methods=['GET'])
def listar_modelos():
    return ctrl.all()

#EndPoint para rastrear por Marca 
@modelos_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_modelo(id):
   
    answer = ctrl.rastrear(id)
    return jsonify(answer)

#EndPoint para Buscar 
@modelos_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_modelo(id):
    return ctrl.buscar(id)

#EndPoint para Crear
@modelos_bp.route('/crear', methods=['POST'])
def crear_modelo():
    datos = request.get_json(silent=True) or {}
    return ctrl.crear(datos)

#EndPoint para Cambiar el Estado
@modelos_bp.route('/estado/<int:id>', methods=['PUT'])
def estado_modelo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.estado(id, datos)

#EndPoint para Actualizar
@modelos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_modelo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.editar(datos, id=id)

#EndPoint para Eliminar
@modelos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_modelo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.eliminar(datos, id=id)