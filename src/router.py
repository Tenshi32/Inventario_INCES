from flask import Flask, request, jsonify, session, make_response, send_from_directory
from flask_cors import CORS
import os

app = Flask(__name__)
CORS(app) # Evita errores de bloqueo en el navegador 

#------------------- RUTAS ------------------

#------------------- 1) DEPENDENCIAS ------------------
from routers.dependencias_router import dependencias_bp

app.register_blueprint(dependencias_bp)

#------------------- 2) DISPOSITIVOS ------------------
from routers.dispositivos_router import dispositivos_bp

app.register_blueprint(dispositivos_bp)

#------------------- 3) ESTACIONES DE TRABAJO ------------------
from routers.estaciones_router import estaciones_bp

app.register_blueprint(estaciones_bp)

#------------------- 4) ESTADOS ------------------
from routers.estados_router import estados_bp

app.register_blueprint(estados_bp)

#------------------- 5) MARCAS ------------------
from routers.marcas_router import marcas_bp

app.register_blueprint(marcas_bp)

#------------------- 6) STATUS ------------------
from routers.status_router import status_bp

app.register_blueprint(status_bp)

#------------------- 7) TIPO DE SERVICIOS ------------------
from routers.tipo_servicios_router import tipo_servicios_bp

app.register_blueprint(tipo_servicios_bp)

#------------------- 8) TIPO DE DISPOSITIVOS ------------------
from routers.tipo_dispositivos_router import tipo_dispositivos_bp

app.register_blueprint(tipo_dispositivos_bp)

#------------------- 9) TIPO DE CONSUMIBLES ------------------
from routers.tipo_consumibles_router import tipo_consumibles_bp

app.register_blueprint(tipo_consumibles_bp)

#------------------- 10) MODELOS ------------------
from routers.modelos_router import modelos_bp

app.register_blueprint(modelos_bp)

#------------------- 11) USUARIO ------------------
from routers.usuarios_router import usuarios_bp

app.register_blueprint(usuarios_bp)

#------------------- 12) INTERNO ------------------
# from routers.internos_router import internos_bp

# app.register_blueprint(internos_bp)

if __name__ == '__main__':
    app.run(debug=True, threaded=True, host='127.0.0.1', port=5000)