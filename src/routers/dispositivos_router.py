from controller.dispositivos_controller import DispositivosController
from flask import Blueprint, request, jsonify

ctrl = DispositivosController()

dispositivos_bp = Blueprint('dispositivos', __name__, url_prefix='/dispositivos')

#EndPoint para listar los Dispositivos
@dispositivos_bp.route('/listar', methods=['GET'])
def listar_dispositivos():
    datos = request.args
    return ctrl.listar(datos)

@dispositivos_bp.route('/metricas', methods=['GET'])
def listar_metricas():
    return ctrl.listar_metricas()

#EndPoint para Buscar el Dispositivo
@dispositivos_bp.route('/buscar/<int:id>', methods=['GET'])
def buscar_dispositivo(id):
    return ctrl.buscar(id)

#EndPoint para Rastrear el Dispositivo
@dispositivos_bp.route('/rastrear/<int:id>', methods=['GET'])
def rastrear_dispositivo(id):
    tipo_dispositivo = request.args.get('tipo_dispositivo')
    return ctrl.rastrear(id, tipo_dispositivo)

#EndPoint para Cambiar el Estado del Dispositivo
@dispositivos_bp.route('/existe/<string:id>/<int:tipo_dispositivo>', methods=['GET'])
def existe_dispositivo(tipo_dispositivo, id):
    return ctrl.existe(tipo_dispositivo, id)

@dispositivos_bp.route('/listaDeviceReport', methods=['POST'])
def lista_device_report():
    datos = request.get_json()
    return ctrl.lista_device_report(datos)

#EndPoint para Crear el Dispositivo
@dispositivos_bp.route('/crear', methods=['POST'])
def crear_dispositivo():
    datos = request.get_json(silent=True) or {}
    return ctrl.crear(datos)

#EndPoint para Cambiar el Estado del Dispositivo
@dispositivos_bp.route('/estado/<int:id>', methods=['PUT'])
def estado_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.estado(datos, id)

#EndPoint para Actualizar el Dispositivo
@dispositivos_bp.route('/actualizar/<int:id>', methods=['PUT'])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True) or {}
    return ctrl.editar(datos, id=id)

#EndPoint para Eliminar el Dispositivo
@dispositivos_bp.route('/eliminar/<int:id>', methods=['DELETE'])
def eliminar_dispositivo(id):
    return ctrl.eliminar(id=id)