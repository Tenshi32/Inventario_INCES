from controller.marcas_controller import MarcasController
from flask import Blueprint, jsonify, request

ctrl = MarcasController()

marcas_bp = Blueprint('marcas', __name__, url_prefix='/marcas')

#EndPoint para listar
@marcas_bp.route('/listar', methods=['GET'])
def listar_marcas():
    return ctrl.all()

#EndPoint para Buscar 
@marcas_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_marca(id):
    return ctrl.buscar(id)

#EndPoint para Rastrear
@marcas_bp.route('/rastrear', methods=['GET'])
def rastrear_marca():
    q = (request.args.get("q") or "").strip() 
    answer = ctrl.rastrear(q)
    return jsonify({"results": answer})

#EndPoint para Crear
@marcas_bp.route('/crear', methods=['POST'])
def crear_marca():
    datos = request.get_json(silent=True) or {}
    return ctrl.crear(datos)

#EndPoint para Cambiar el Estado
@marcas_bp.route('/estado/<int:id>', methods=['PUT'])
def estado_marca(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.estado(datos, id=id)

#EndPoint para Actualizar
@marcas_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_marca(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.editar(datos, id=id)

#EndPoint para Eliminar
@marcas_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_marca(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.eliminar(id=id)