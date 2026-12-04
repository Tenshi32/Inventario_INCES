from flask import jsonify

from model.db_connect import DbConnect

class DispositivosModel:

    def __init__(self):
        self.db = DbConnect().connect()

    def get_all_device_report(self, tipo_dispositivo=None, status=None, marca=None, modelo=None):
        conn = DbConnect().connect()
        cursor = conn.cursor(dictionary=True)
        try:

            condiciones = []
            parametros = []

            if tipo_dispositivo and str(tipo_dispositivo).strip() != "0":
                condiciones.append("dispositivos.id_tipo_dispositivo = %s")
                parametros.append(str(tipo_dispositivo).strip())
    
            if status and str(status).strip() != "0":
                condiciones.append("tipo_status.id_tipo_status = %s")
                parametros.append(str(status).strip())
    
            if marca and str(marca).strip() != "0":
                condiciones.append("marcas.id_marcas = %s")
                parametros.append(str(marca).strip())
    
            if modelo and str(modelo).strip() != "0":
                condiciones.append("modelos.id_modelos = %s")
                parametros.append(str(modelo).strip())

            where_clause = f"WHERE {' AND '.join(condiciones)} " if condiciones else ""

            sql = ("SELECT tipo_status.statu, tipo_status.id_tipo_status, modelos.modelo, marcas.marca, tipo_dispositivos.tipo_dispositivo, "
            "dispositivos.id_dispositivo, dispositivos.cd_dispositivo, dispositivos.serial "
            "FROM dispositivos "
            "LEFT JOIN tipo_dispositivos ON dispositivos.id_tipo_dispositivo = tipo_dispositivos.id_tipo_dispositivo "
            "LEFT JOIN marcas ON dispositivos.id_marca = marcas.id_marcas "
            "LEFT JOIN modelos ON dispositivos.id_modelo = modelos.id_modelos "
            "LEFT JOIN tipo_status ON dispositivos.id_status = tipo_status.id_tipo_status "
            f"{where_clause}"
            "ORDER BY dispositivos.fecha_carga DESC ")


            cursor.execute(sql, tuple(parametros, ))
            print(sql)
            return cursor.fetchall()
    
        finally:
            cursor.close()
            if conn:
                conn.close()
    
        #buscador todos los dispositivos
     
    #buscador todos los dispositivos
    def get_all_device(self,offset, limit, search=None, tipo=None):
        conn = DbConnect().connect()
        cursor = conn.cursor(dictionary=True)
        try:

            condiciones = []
            parametros = []

            texto_busqueda = (search or "").strip()
            if texto_busqueda:
                patron = f"%{texto_busqueda}%"
                condiciones.append(
                    "("
                    "dispositivos.cd_dispositivo LIKE %s OR "
                    "dispositivos.serial LIKE %s OR "
                    "marcas.marca LIKE %s OR "
                    "modelos.modelo LIKE %s OR "
                    "tipo_status.statu LIKE %s"
                    ")"
                )
                parametros.extend([patron] * 5)

            tipo_filtro = (tipo or "").strip()
            if tipo_filtro:
                condiciones.append("tipo_dispositivos.id_tipo_dispositivo = %s")
                parametros.append(tipo_filtro)
            
            where_clause = f"WHERE {' AND '.join(condiciones)} " if condiciones else ""

            sql = ("SELECT tipo_status.statu, tipo_status.id_tipo_status, modelos.modelo, marcas.marca, tipo_dispositivos.tipo_dispositivo, "
            "dispositivos.id_dispositivo, dispositivos.cd_dispositivo, dispositivos.serial "
            "FROM dispositivos "
            "LEFT JOIN tipo_dispositivos ON dispositivos.id_tipo_dispositivo = tipo_dispositivos.id_tipo_dispositivo "
            "LEFT JOIN marcas ON dispositivos.id_marca = marcas.id_marcas "
            "LEFT JOIN modelos ON dispositivos.id_modelo = modelos.id_modelos "
            "LEFT JOIN tipo_status ON dispositivos.id_status = tipo_status.id_tipo_status "
            f"{where_clause}"
            "ORDER BY dispositivos.fecha_carga DESC LIMIT %s OFFSET %s")

            cursor.execute(sql, (parametros + [limit, offset]))
            all_device = cursor.fetchall()

            sql_count = ("SELECT COUNT(*) AS total FROM dispositivos")

            cursor.execute(sql_count)
            total_records = cursor.fetchone()

            return [all_device, total_records['total']]
    
        finally:
            cursor.close()
            if conn:
                conn.close()
    
        #buscador todos los dispositivos
    
    def get_all_metricas(self):

        conn = DbConnect().connect()
        cursor = conn.cursor(dictionary=True)

        try:

            sql_count = ("SELECT "
            "COUNT(*) AS total, "
            "COALESCE(SUM(CASE WHEN id_status = 1 THEN 1 ELSE 0 END), 0) AS operativos, "
            "COALESCE(SUM(CASE WHEN id_status = 2 THEN 1 ELSE 0 END), 0) AS inoperativos, "
            "cd_dispositivo AS ultimo_codigo "
            "FROM dispositivos "
            "ORDER BY id_dispositivo DESC LIMIT 1")

            cursor.execute(sql_count)
            total_records = cursor.fetchone()

            return total_records
    
        finally:
            cursor.close()
            if conn:
                conn.close()
    
    #buscador dispositivos especifico por id
    def get_device(self, id):
        conn = DbConnect().connect()
        cursor = conn.cursor(dictionary=True)
        sql = ("SELECT tipo_status.statu, tipo_status.id_tipo_status, modelos.modelo, modelos.id_modelos, marcas.marca, marcas.id_marcas, "
        "tipo_dispositivos.tipo_dispositivo, tipo_dispositivos.id_tipo_dispositivo, dispositivos.id_dispositivo, "
        "dispositivos.cd_dispositivo, dispositivos.posee_marca, dispositivos.posee_modelo, dispositivos.posee_serial, "
        "dispositivos.serial, dispositivos.descripcion_general, dispositivos.observaciones_tecnicas "
        "FROM dispositivos "
        "LEFT JOIN tipo_dispositivos ON dispositivos.id_tipo_dispositivo = tipo_dispositivos.id_tipo_dispositivo "
        "LEFT JOIN marcas ON dispositivos.id_marca = marcas.id_marcas "
        "LEFT JOIN modelos ON dispositivos.id_modelo = modelos.id_modelos "
        "LEFT JOIN tipo_status ON dispositivos.id_status = tipo_status.id_tipo_status " 
        "WHERE dispositivos.id_dispositivo = %s")
        cursor.execute(sql, (id, ));

        row = cursor.fetchone()
        cursor.close()
        return row
    
    #buscador dispositivos especifico por id
    def rastrear_dispositivo_est_trabajo(self, id, EstTrabajo):
        sql = "SELECT * FROM dispositivos " \
        "INNER JOIN marcas ON dispositivos.id_marca = marcas.id_marcas " \
        "INNER JOIN modelos ON dispositivos.id_modelo = modelos.id_modelos " \
        "INNER JOIN tipo_status ON dispositivos.id_status = tipo_status.id_tipo_status " \
        "WHERE id_tipo_dispositivo = %s AND (cd_dispositivo = %s OR serial = %s)"
        self.cursor.execute(sql, (EstTrabajo, id, id))

        row = self.cursor.fetchone()
        return row

    #buscador si existe dispositivo por tipo de categoria y valor (codigo o serial)
    def get_dispositivo_if_exist(self, tipo_categoria, valor):
        cursor = self.db.cursor(dictionary=True)
        sql = "SELECT id_dispositivo FROM dispositivos WHERE id_tipo_dispositivo = %s AND (cd_dispositivo = %s OR serial = %s) LIMIT 1"
        cursor.execute(sql, (tipo_categoria, valor, valor,))

        row = cursor.fetchone()
        print(f"Resultado de la consulta: {row}")  # Debugging line

        cursor.close()
        return row

    # crear dispositivo
    def create_device(self, datos):
        cursor = self.db.cursor(dictionary=True)
        sql = "INSERT INTO dispositivos(posee_codigo, cd_dispositivo, posee_marca, posee_modelo, id_marca, id_modelo, id_tipo_dispositivo, posee_serial, serial, descripcion_general, observaciones_tecnicas, id_status) \
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)"
      
        try: 
            cursor.execute(sql, tuple(datos))
            self.db.commit()

            nuevo_id = cursor.lastrowid
            if not nuevo_id:
                return None

            retorno = self.get_device(nuevo_id)
            return retorno

        except Exception as e:
            self.db.rollback()
            print(f"Error inesperado: {e}")
            return None
        
        finally:
            cursor.close()
    
    # editar dispositivo
    def update_device(self, datos, id):

        cursor = self.db.cursor(dictionary=True)

        sql = "UPDATE dispositivos SET posee_codigo=%s, cd_dispositivo=%s, posee_marca=%s, posee_modelo=%s, id_marca=%s, id_modelo=%s, id_tipo_dispositivo=%s, posee_serial=%s, serial=%s, descripcion_general=%s, observaciones_tecnicas=%s, id_status=%s \
        WHERE id_dispositivo=%s"

        try: 
            cursor.execute(sql, tuple(datos) + (id,))
            self.db.commit()
            
            retorno = self.get_device(datos[12])
            return retorno

        except Exception as e:
            self.db.rollback()
            print(f"Error inesperado: {e}")
            return None
    
    # cambiar estado dispositivo
    def status_device(self, datos):
        cursor = self.db.cursor(dictionary=True)

        sql = "UPDATE dispositivos SET id_status = %s " \
        "WHERE id_dispositivo = %s"

        try: 
            cursor.execute(sql, tuple(datos))
            self.db.commit()

            retorno = self.get_device(datos[1])
            return retorno

        except Exception as e:
            self.db.rollback()
            print(f"Error inesperado: {e}")
            return None
    
    # eliminar dispositivo
    def delete_device(self, id):
        cursor = self.db.cursor(dictionary=True)

        sql = "UPDATE dispositivos SET id_status = 3 " \
        "WHERE id_dispositivo = %s"

        try: 
            cursor.execute(sql, (id))
            self.db.commit()
            return cursor.rowcount

        except Exception as e:
            self.db.rollback()
            print(f"Error inesperado: {e}")
            return None