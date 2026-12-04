from flask import jsonify
from model.db_connect import DbConnect

class UsuariosModel:

    def get_usuario(self, id):
        sql = "SELECT * FROM usuarios WHERE cedula = %s "
        self.cursor.execute(sql, (id,))

        row = self.cursor.fetchone()
        return row
    
    def get_all_usuarios(offset, limit, search):
        conn = DbConnect().connect()
        cursor = conn.cursor(dictionary=True)
        try:
            sql = "SELECT * FROM usuarios ORDER BY fecha_creacion DESC"
            cursor.execute(sql)

            all_usuarios = cursor.fetchall()

            sql_count = ("SELECT COUNT(*) AS total FROM dispositivos")
            
            cursor.execute(sql_count)
            total_records = cursor.fetchone()

            return [all_usuarios, total_records['total']]
        finally:
            cursor.close()
            if conn:
                conn.close()

    def create_usuario(self, datos):
        cursor = self.db.cursor(dictionary=True)
        sql = "INSERT INTO usuarios (cedula, nombre, apellido, correo, cargo, telefono, status_usuario) " \
        "VALUES (%s, %s, %s, %s, %s, %s, %s)"
      
        try: 
            cursor.execute(sql, tuple(datos))
            self.db.commit()
            return self.cursor.lastrowid

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

        finally:
            cursor.close()

    def update_usuario(self, datos):
        sql = "UPDATE usuarios SET cedula = %s, nombre = %s, apellido = %s, correo = %s, cargo = %s, telefono = %s, status_usuario = %s" \
        "WHERE cedula = %s"
        
        try: 
            self.cursor.execute(sql, tuple(datos))
            self.conn.commit()
            return self.cursor.rowcount

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None
        
    def toggle_usuario(self, datos):
        sql = "UPDATE usuarios SET status_usuario = %s" \
        " WHERE cedula = %s"
        
        try: 
            self.cursor.execute(sql, tuple(datos))
            self.conn.commit()
            return self.cursor.lastrowid

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None

    def delete_usuario(self, id):
        sql = "DELETE FROM usuarios WHERE cedula = %s"
        try: 
            self.cursor.execute(sql, (id))
            self.conn.commit()
            return self.cursor.rowcount

        except Exception as e:
            self.conn.rollback()
            print(f"Error inesperado: {e}")
            return None
