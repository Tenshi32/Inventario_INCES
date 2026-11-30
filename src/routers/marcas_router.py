from controller.marcas_controller import MarcasController
from flask import Blueprint, request

marcas_bp = Blueprint('marcas', __name__, url_prefix='/marcas')

@marcas_bp.route('/crear', methods=['POST'])
def crear_marca():
    datos = request.get_json(silent=True) or {}
    return MarcasController.crear(datos)

@marcas_bp.route('/listar', methods=['GET'])
def listar_marcas():
    return MarcasController.all()

    """  if accion == 'Buscar':
            query = request.args.get('q', '').strip()
            answer = ctrl.rastrear_marca(query)
            return jsonify({"results": answer}) """
    
@marcas_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_estacion(id):
    return MarcasController.rastrear(id)

@marcas_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_estacion(id):
    datos = request.get_json(silent=True) or {}
    return MarcasController.editar(datos, id=id)

@marcas_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_estacion(id):
    datos = request.get_json(silent=True) or {}
    return MarcasController.eliminar(datos, id=id)