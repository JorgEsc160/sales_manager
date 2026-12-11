import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Chopper.2001",
        database="gestor_gastos"
    )

def add_user(nombre, cel, email):
    conn = conectar()
    cursor = conn.cursos()
    cursor.execute("INSERT INTO user (nombre, cel, email) VALUES(%s, %s, %s)")