from flask import Flask, request, jsonify, session, make_response, send_from_directory
from flask_cors import CORS
import os

#Controllers 
from routers.tipo_servicios_router import tipo_servicios
from routers.tipo_dispositivos_router import tipo_dispositivos
from routers.tipo_consumibles_router import tipo_consumibles
from routers.usuario_router import usuario
from routers.interno_router import interno
from routers.login_router import login
from routers.marcas_router import marcas
from routers.estados_router import estados
from routers.status_router import status
from routers.modelos_router import modelos
from routers.dispositivos_router import dispositivos
from routers.estaciones_router import estacionesTrabajo

app = Flask(__name__)
CORS(app) # Evita errores de bloqueo en el navegador 

#------------------- RUTAS ------------------

#------------------- DEPENDENCIAS ------------------
from routers.dependencias_router import dependencias_bp

app.register_blueprint(dependencias_bp)

#------------------- USUARIO ------------------
@app.route('/Usuario/crear', methods=['POST', 'OPTIONS'])
def crear_usuario():
    return usuario('crear')

@app.route('/Usuario/listar', methods=['GET', 'OPTIONS'])
def listar_usuarios():
    return usuario('listar')

@app.route('/Usuario/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_usuario(id):
    return usuario('obtener', id=id)

@app.route('/Usuario/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_usuario(id):
    return usuario('actualizar', id=id)

@app.route('/Usuario/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_usuario(id):
    return usuario('eliminar', id=id)


#------------------- INTERNO ------------------
@app.route('/Interno/crear', methods=['POST', 'OPTIONS'])
def crear_interno():
    return usuario('crear')

@app.route('/Interno/listar', methods=['GET', 'OPTIONS'])
def listar_interno():
    return usuario('listar')

@app.route('/Interno/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_interno(id):
    return usuario('obtener', id=id)

@app.route('/Interno/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_interno(id):
    return usuario('actualizar', id=id)

@app.route('/Interno/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_interno(id):
    return usuario('eliminar', id=id)

#------------------- MODELOS ------------------
@app.route('/Modelos/crear', methods=['POST', 'OPTIONS'])
def crear_modelo():
    return modelos('crear')

@app.route('/Modelos/listar', methods=['GET', 'OPTIONS'])
def listar_modelos():
    return modelos('listar')

@app.route('/Modelos/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_modelo(id):
    return modelos('obtener', id=id)

@app.route('/Modelos/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_modelo(id):
    return modelos('actualizar', id=id)

@app.route('/Modelos/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_modelo(id):
    return modelos('eliminar', id=id)

#------------------- MARCAS ------------------
@app.route('/Marcas/crear', methods=['POST', 'OPTIONS'])
def crear_marca():
    return marcas('crear')

@app.route('/Marcas/listar', methods=['GET', 'OPTIONS'])
def listar_marcas():
    return marcas('listar')

@app.route('/Marcas/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_marca(id):
    return marcas('obtener', id=id)

@app.route('/Marcas/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_marca(id):
    return marcas('actualizar', id=id)

@app.route('/Marcas/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_marca(id):
    return marcas('eliminar', id=id)

#------------------- DISPOSITIVOS ------------------
@app.route('/Dispositivos/crear', methods=['POST', 'OPTIONS'])
def crear_dispositivo():
    return dispositivos('crear')

@app.route('/Dispositivos/listar', methods=['GET', 'OPTIONS'])
def listar_dispositivos():
    return dispositivos('listar')

@app.route('/Dispositivos/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_dispositivo(id):
    return dispositivos('obtener', id=id)

@app.route('/Dispositivos/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_dispositivo(id):
    return dispositivos('actualizar', id=id)

@app.route('/Dispositivos/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_dispositivo(id):
    return dispositivos('eliminar', id=id)

#------------------- ESTACIONES DE TRABAJO ------------------
@app.route('/EstacionesTrabajo/crear', methods=['POST', 'OPTIONS'])
def crear_estacion_trabajo():
    return estacionesTrabajo('crear')

@app.route('/EstacionesTrabajo/listar', methods=['GET', 'OPTIONS'])
def listar_estaciones_trabajo():
    return estacionesTrabajo('listar')

@app.route('/EstacionesTrabajo/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_estacion_trabajo(id):
    return estacionesTrabajo('obtener', id=id)

@app.route('/EstacionesTrabajo/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_estacion_trabajo(id):
    return estacionesTrabajo('actualizar', id=id)

@app.route('/EstacionesTrabajo/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_estacion_trabajo(id):
    return estacionesTrabajo('eliminar', id=id)

#------------------- TIPO DE SERVICIOS ------------------
@app.route('/tipo_servicios/crear', methods=['POST', 'OPTIONS'])
def crear_tipo_servicio():
    return tipo_servicios('crear')

@app.route('/tipo_servicios/listar', methods=['GET', 'OPTIONS'])
def listar_tipos_servicio():
    return tipo_servicios('listar')

@app.route('/tipo_servicios/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_tipo_servicio(id):
    return tipo_servicios('obtener', id=id)

@app.route('/tipo_servicios/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_tipo_servicio(id):
    return tipo_servicios('actualizar', id=id)

@app.route('/tipo_servicios/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_tipo_servicio(id):
    return tipo_servicios('eliminar', id=id)

#------------------- TIPO DE DISPOSITIVOS ------------------
@app.route('/tipo_dispositivos/crear', methods=['POST', 'OPTIONS'])
def crear_tipo_dispositivo():
    return tipo_dispositivos('crear')

@app.route('/tipo_dispositivos/listar', methods=['GET', 'OPTIONS'])
def listar_tipos_dispositivo():
    return tipo_dispositivos('listar')

@app.route('/tipo_dispositivos/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_tipo_dispositivo(id):
    return tipo_dispositivos('obtener', id=id)

@app.route('/tipo_dispositivos/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_tipo_dispositivo(id):
    return tipo_dispositivos('actualizar', id=id)

@app.route('/tipo_dispositivos/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_tipo_dispositivo(id):
    return tipo_dispositivos('eliminar', id=id)

#------------------- TIPO DE CONSUMIBLES ------------------
@app.route('/tipo_consumibles/crear', methods=['POST', 'OPTIONS'])
def crear_tipo_consumible():
    return tipo_consumibles('crear')

@app.route('/tipo_consumibles/listar', methods=['GET', 'OPTIONS'])
def listar_tipos_consumible():
    return tipo_consumibles('listar')

@app.route('/tipo_consumibles/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_tipo_consumible(id):
    return tipo_consumibles('obtener', id=id)

@app.route('/tipo_consumibles/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_tipo_consumible(id):
    return tipo_consumibles('actualizar', id=id)

@app.route('/tipo_consumibles/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_tipo_consumible(id):
    return tipo_consumibles('eliminar', id=id)

#------------------- ESTADOS ------------------
@app.route('/estados/crear', methods=['POST', 'OPTIONS'])
def crear_estado():
    return estados('crear')

@app.route('/estados/listar', methods=['GET', 'OPTIONS'])
def listar_estados():
    return estados('listar')

@app.route('/estados/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_estado(id):
    return estados('obtener', id=id)

@app.route('/estados/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_estado(id):
    return estados('actualizar', id=id)

@app.route('/estados/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_estado(id):
    return estados('eliminar', id=id)

#------------------- STATUS ------------------
@app.route('/Status/crear', methods=['POST', 'OPTIONS'])
def crear_status():
    return status('crear')

@app.route('/Status/listar', methods=['GET', 'OPTIONS'])
def listar_status():
    return status('listar')

@app.route('/Status/obtener/<int:id>', methods=['GET', 'OPTIONS'])
def obtener_status(id):
    return status('obtener', id=id)

@app.route('/Status/actualizar/<int:id>', methods=['PUT', 'OPTIONS'])
def actualizar_status(id):
    return status('actualizar', id=id)

@app.route('/Status/eliminar/<int:id>', methods=['DELETE', 'OPTIONS'])
def eliminar_status(id):
    return status('eliminar', id=id)

if __name__ == '__main__':
    app.run(debug=True, threaded=True, host='127.0.0.1', port=5000)