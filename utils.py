from functions import *

def menu(opcion):
    match opcion:
        case "1":
            agregar_usuario()
        case "2":
            agregar_producto()
        case "3":
            agregar_pedido()
        case "4":
            mostrar_usuarios()
        case "5":
            mostrar_producto()
        case "6":
            mostrar_pedidos()
        case "7":
            print("saliendo...")
            return False
        case _:
            print("Ingrese una opcion valida")
        
        
        