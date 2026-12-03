from model.db_connect import DbConnect

class ModelosModel:

    def __init__(self):
        self.db = DbConnect().connect()

    #buscador modelo especifico por id
    def get(self, id):
        sql = "SELECT * FROM modelos WHERE id_modelos = %s AND id_modelos = 1"
        self.cursor.execute(sql, (id))

        row = self.cursor.fetchone()
        return row

    #buscador all de modelos
    def get_all(self):
        cursor = self.db.cursor(dictionary=True)

        sql = "SELECT * FROM modelos " \
        "INNER JOIN marcas ON modelos.id_marca = marcas.id_marcas " \
        "WHERE modelos.estado_modelo != 3 ORDER BY id_modelos DESC"
        cursor.execute(sql)

        all_modelos = cursor.fetchall()
        return all_modelos

    def get_modelos_for_marca(self, id):
        cursor = self.db.cursor(dictionary=True)

        sql = "SELECT id_modelos, modelo FROM modelos WHERE id_marca = %s"
        cursor.execute(sql, (id, ))

        model_list = cursor.fetchall()
        cursor.close()
        return model_list

    def create(self, datos):
 
        respuestaValidacion = self.existe(datos[1], datos[0])

        if respuestaValidacion is not None and respuestaValidacion != "":
            return respuestaValidacion["id_modelos"]
        
        cursor = self.db.cursor(dictionary=True)
        sql = "INSERT INTO modelos (id_marca, modelo, estado_modelo) " \
        "VALUES (%s, %s, %s)"

        try:
            cursor.execute(sql, tuple(datos))
            repuesta = cursor.lastrowid
            self.db.commit()
            cursor.close()
            return repuesta

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

    def status(self, datos):
        sql = "UPDATE modelos SET estado_modelo = %s " \
        "WHERE id_modelos = %s"

        try: 
            self.cursor.execute(sql, tuple(datos))
            self.conn.commit()
            return self.cursor.rowcount

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

    def update(self, datos):
        sql = "UPDATE modelos SET id_marca = %s, modelo = %s " \
        "WHERE id_modelos = %s"

        try: 
            self.cursor.execute(sql, tuple(datos))
            self.conn.commit()
            return self.cursor.rowcount

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

    def delete(self, datos):
        sql = "UPDATE modelos SET estado_modelo = 3 "
        "WHERE id_modelos = %s"

        try: 
            self.cursor.execute(sql, tuple(datos))
            self.conn.commit()
            return self.cursor.rowcount

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

    def existe(self, dato1, dato2=None):
        cursor = self.db.cursor(dictionary=True)
        sqlValidar = "SELECT id_modelos FROM modelos WHERE UPPER(modelo) = UPPER(%s) AND id_marca = %s"
        cursor.execute(sqlValidar,(dato1, dato2))
        respuesta = cursor.fetchone()
        cursor.close()
        return respuesta