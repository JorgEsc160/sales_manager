from utils import menu

def main():

    print("----------GESTOR DE NEGOCIO----------")

    while True:
        print("\n---BIENVENIDO---")
        print("1. Agregar usuario.")
        print("2. Agregar producto.")
        print("3. Agregar pedido.")
        print("4. Mostrar usuarios.")
        print("5. Mostrar productos.")
        print("6. Mostrar pedidos.")
        print("7. Salir")
        opcion = input("Seleccione una opción: ")
        if menu(opcion) == False:
            break

if __name__ == '__main__':
    main()