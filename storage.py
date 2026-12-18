import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()

#inicializamos la conexcion a la bd
def conectar():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
    )

#funcion para agregar usuarios a la bd
def add_user(nombre, email, cel):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO usuario (nombre, email, cel) VALUES(%s, %s, %s)",
                   (nombre, email, cel)
        )
    conn.commit()
    cursor.close()
    conn.close()

def listar_usuarios():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, nombre, email, cel FROM usuario")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

def add_producto(producto_nom, precio, stock):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO producto (producto_nom, precio, stock) VALUES(%s, %s, %s)",
                   (producto_nom, precio, stock)
        )
    conn.commit()
    cursor.close()
    conn.close()    

def listar_productos():
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT id, producto_nom, precio, stock FROM producto")
    result = cursor.fetchall()
    cursor.close()
    conn.close()
    return result

def add_pedido(usuario_id, producto_id, cantidad):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser mayor a 0")
    
    conn = conectar()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "UPDATE producto SET stock = stock - %s WHERE id = %s AND stock >= %s",
            (cantidad, producto_id, cantidad),
        )
        if cursor.rowcount == 0:
            conn.rollback()
            raise ValueError("Stock insuficiente o producto inexistente")
        
        cursor.execute(
            "INSERT INTO pedidos (usuario_id, producto_id, cantidad) VALUES (%s, %s, %s)",
            (usuario_id, producto_id, cantidad),
        )
        conn.commit()
    except mysql.connector.Error:
        raise
    finally:
        cursor.close()
        conn.close()
   