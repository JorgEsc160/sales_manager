import mysql.connector

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="***********",
        database="gestor_gastos"
    )

def add_user(nombre, cel, email):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO user (nombre, cel, email) VALUES(%s, %s, %s)",
                   (nombre, cel, email)
        )
    conn.commit()
    cursor.close()
    conn.close()

def add_producto(producto_nom, precio, stock):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO producto (producto_nom, precio, stock) VALUES(%s, %s, %s)",
                   (producto_nom, precio, stock)
        )
    conn.commit()
    cursor.close()
    conn.close()    