from controller.dispositivos_controller import DispositivosController
from flask import Blueprint, request, jsonify

dispositivos_bp = Blueprint('dispositivos', __name__, url_prefix='/dispositivos')

@dispositivos_bp.route('/listar', methods=['GET'])
def listar_dispositivos():

    datos = request.args
    return DispositivosController.listar(datos)


@dispositivos_bp.route('/crear', methods=['POST'])
def crear_dispositivo():
    datos = request.get_json(silent=True) or {}
    return DispositivosController.crear(datos)

@dispositivos_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_dispositivo(id):
    return DispositivosController.buscar(id)

@dispositivos_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_dispositivo(id):
    tipo_dispositivo = request.args.get('tipo_dispositivo')
    return DispositivosController.rastrear(id, tipo_dispositivo)

@dispositivos_bp.route('/estado/<int:id>', methods=['GET'])
def estado_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return DispositivosController.estado(id, datos)

@dispositivos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return DispositivosController.editar(datos, id=id)

@dispositivos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return DispositivosController.eliminar(datos, id=id)