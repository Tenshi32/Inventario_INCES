from controller.modelo_controller import ModelosController      
from flask import Blueprint, request

modelos_bp = Blueprint('modelos', __name__, url_prefix='/modelos')

@modelos_bp.route('/crear', methods=['POST'])
def crear_modelo():
    datos = request.get_json(silent=True) or {}
    return ModelosController.crear(datos)

@modelos_bp.route('/listar', methods=['GET'])
def listar_modelos():
    return ModelosController.all()

    """  if accion == 'ForDivice':
            query = request.args.get('q', '').strip()
            marca = request.args.get('marca')
            answer = ctrl.modelos_for_device(marca)
            return jsonify(answer)
    """
    
@modelos_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_modelo(id):
    return ModelosController.rastrear(id)

@modelos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_modelo(id):
    datos = request.get_json(silent=True) or {}
    return ModelosController.editar(datos, id=id)

@modelos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_modelo(id):
    datos = request.get_json(silent=True) or {}
    return ModelosController.eliminar(datos, id=id)