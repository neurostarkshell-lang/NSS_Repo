from flask import Flask
import mysql.connector
import os
import time

app = Flask(__name__)

def conectar_db():
    return mysql.connector.connect(
        host=os.getenv("MYSQL_HOST"),
        user=os.getenv("MYSQL_USER"),
        password=os.getenv("MYSQL_PASSWORD"),
        database=os.getenv("MYSQL_DATABASE"),
        port=os.getenv("MYSQL_PORT")
    ) #Conexion con base de datos

def inicializar_db():
    for intento in range(10):
        try:
            conn = conectar_db()
            cursor = conn.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS usuarios (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    nombre VARCHAR(100)
                )
            """)

            cursor.execute("SELECT COUNT(*) FROM usuarios")
            total = cursor.fetchone()[0]

            if total == 0:
                cursor.execute("INSERT INTO usuarios (nombre) VALUES ('Yeredith')")
                cursor.execute("INSERT INTO usuarios (nombre) VALUES ('Docker Flask')")
                conn.commit()

            cursor.close()
            conn.close()
            print("Base de datos inicializada")
            return

        except Exception as e:
            print("Esperando MySQL...", e)
            time.sleep(3)

@app.route("/")
def hello():

    try:
        conn = conectar_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM usuarios")
        datos = cursor.fetchall()

        cursor.close()
        conn.close()

        html = "<h1>Conexión Flask + MySQL con Docker</h1><ul>"

        for fila in datos:
            html += f"<li>{fila[0]} - {fila[1]}</li>"

        html += "</ul>"

        return html

    except Exception as e:
        return f"Error conectando a MySQL: {e}"
    
if __name__ == "__main__":
    inicializar_db()
    app.run(host="0.0.0.0", port=5000, debug=True)