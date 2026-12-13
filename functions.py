from storage import *

def agregar_usuario():
    nombre = input("Ingrese el nombre del usuario: ")
    correo = input("Ingrese el correo del usuario: ")
    celular = input("Ingrese el número de celular del usuario: ")
    add_user(nombre, correo, celular)

def mostrar_usuarios():
    print("---Lista de usuarios---")
    for u in listar_usuarios():
        print(f"ID: {u['id']} - Nombre: {u['nombre']} - Email: {u['email']} - Cel: {u['cel']}")  

def agregar_producto():
    producto_nom = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    stock = int(input("Ingrese el stock actual del producto:"))
    add_producto(producto_nom, precio, stock)

def mostrar_producto():
    print("---Lista de productos---")
    for p in listar_productos():
        print(f"ID: {p['id']} - Producto: {p['producto_nom']} - Precio: {p['precio']:,.0f} - Stock: {p['stock']}")
    

def agregar_pedido():
    mostrar_usuarios()
    usuario_id = int(input("ID del usuario: "))
    if usuario_id not in [u['id'] for u in listar_usuarios()]:
        print("Ese usuario no existe.")
        return

    mostrar_producto()
    producto_id = int(input("ID del producto: "))
    producto = next((p for p in listar_productos() if p['id'] == producto_id), None)
    if producto is None:
        print("Ese producto no existe.")
        return

    cantidad = int(input("Cantidad: "))
    if cantidad <= 0 or cantidad > producto['stock']:
        print(f"Cantidad inválida. Stock disponible: {producto['stock']}")
        return

    add_pedido(usuario_id, producto_id, cantidad)
    print("Pedido registrado.")

def mostrar_pedidos():
    print("---Lista de pedidos---")
    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT p.id, u.nombre AS usuario, pr.producto_nom AS producto, p.cantidad
        FROM pedidos p
        JOIN usuario u ON p.usuario_id = u.id
        JOIN producto pr ON p.producto_id = pr.id
    """)
    result = cursor.fetchall()
    cursor.close()
    conn.close()

    for pedido in result:
        print(f"ID: {pedido['id']} - Usuario: {pedido['usuario']} - Producto: {pedido['producto']} - Cantidad: {pedido['cantidad']}")

